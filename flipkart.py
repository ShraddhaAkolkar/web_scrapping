import requests
from bs4 import BeautifulSoup
import pandas as pd
import streamlit as st

Product_name =[]
Prices=[]
Description =[]
Reviews = []
st.title("Flipkart Scraper ")
st.write("scraping Flipkart mobiles sorted by popularity")
if st.button("Start Scraping 🚀"):

    for i in range(1,5):

        url = f"https://www.flipkart.com/search?q=mobiles+under+50000&sort=popularity&page={i}"
        print("Scraping:", url)

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }

        r = requests.get(url, headers=headers)
        #print(r)
        soup = BeautifulSoup(r.text, "lxml")

        box = soup.find("div",class_ ="QSCKDh dLgFEE")


        names = box.find_all("div",class_ ="RG5Slk")
        for i in names:
            Product_name.append(i.text)
        #print(len(Product_name))


        prices= box.find_all("div",class_="hZ3P6w DeU9vF") 
        for i in prices:
            Prices.append(i.text)

        #print("Total Prices:", len(Prices)) 

        desc= box.find_all("ul",class_ = "HwRTzP")

        for i in desc:
            name = i.text
            Description.append(name)

        #print(Description)

        reviews = box.find_all("div",class_ ="MKiFS6")
        for i in reviews:
            Reviews.append(i.text)

        #print("Total Reviews:", Reviews)
        df = pd.DataFrame({
        "Product_name": Product_name,
        "Prices": Prices,
        "Description": Description,
        "Reviews": Reviews
         })
        st.success("✅ Scraping Completed!")
        st.dataframe(df)





