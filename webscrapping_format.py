from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = r"C:\Users\shrad\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"

service = Service(PATH)
driver = webdriver.Chrome(service=service)

driver.get("https://techwithtim.net")
