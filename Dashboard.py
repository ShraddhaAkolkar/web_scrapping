import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

# -----------------------------
# Function to scrape RSS feed
# -----------------------------
def scrape_rss_feed(feed_url):
    r = requests.get(feed_url)

    if r.status_code != 200:
        return pd.DataFrame()

    soup = BeautifulSoup(r.text, "xml")

    items = soup.find_all("item")

    news_list = []

    for item in items:
        title = item.title.text if item.title else "No Title"
        link = item.link.text if item.link else "No Link"
        pub_date = item.pubDate.text if item.pubDate else "No Date"
        description = item.description.text if item.description else ""

        news_list.append({
            "Title": title,
            "Published": pub_date,
            "Link": link,
            "Description": description
        })

    return pd.DataFrame(news_list)


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Sports News Dashboard", layout="wide")

st.title("🏏⚽ Sports News Dashboard ")

# Sidebar
st.sidebar.header("⚙️ Dashboard Controls")

refresh_time = st.sidebar.slider("Auto Refresh (seconds)", 10, 120, 30)

sport_choice = st.sidebar.selectbox(
    "Select Sports Category",
    ["All Sports", "Cricket", "Football", "Tennis", "Formula 1"]
)

if st.sidebar.button("🔄 Refresh Now"):
    st.rerun()

st.sidebar.write("Last Updated:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

# RSS Feed URLs
rss_feeds = {
    "All Sports": "https://feeds.bbci.co.uk/sport/rss.xml",
    "Cricket": "https://feeds.bbci.co.uk/sport/cricket/rss.xml",
    "Football": "https://feeds.bbci.co.uk/sport/football/rss.xml",
    "Tennis": "https://feeds.bbci.co.uk/sport/tennis/rss.xml",
    "Formula 1": "https://feeds.bbci.co.uk/sport/formula1/rss.xml"
}

feed_url = rss_feeds[sport_choice]

# Scrape Data
df = scrape_rss_feed(feed_url)

# Show Output
st.subheader(f"📢 Latest {sport_choice} News")

if df.empty:
    st.error("No data found. Feed may be down.")
else:
    st.success(f"✅ Total News Found: {len(df)}")

    st.dataframe(df, use_container_width=True)

    # Display news cards
    st.subheader("📰 News Preview")
    for i in range(min(10, len(df))):
        st.markdown(f"### {df.loc[i, 'Title']}")
        st.write("📅 Published:", df.loc[i, "Published"])
        st.write(df.loc[i, "Description"])
        st.markdown(f"🔗 [Read Full News]({df.loc[i, 'Link']})")
        st.divider()

    # Download option
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("📥 Download News CSV", csv, "sports_news.csv", "text/csv")

# Auto Refresh
time.sleep(refresh_time)
st.rerun()
