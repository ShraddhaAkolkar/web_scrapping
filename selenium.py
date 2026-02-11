from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://www.google.com/")

wait = WebDriverWait(driver, 30)

# Search keyword
search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
search_box.send_keys("House of Dragon official website")
search_box.send_keys(Keys.ENTER)

print("If captcha comes, solve manually...")

time.sleep(5)

# Click first normal website result (skip videos)
results = driver.find_elements(By.XPATH, "//h3")

for h3 in results:
    text = h3.text.lower()

    # Skip video type results
    if "youtube" in text or "video" in text:
        continue

    # Click first website result
    driver.execute_script("arguments[0].click();", h3)
    break

time.sleep(5)

# Take Screenshot
screenshot_path = r"C:\Project\Web_scrapping\1.Web_scratch\first_page_screenshot.png"
driver.save_screenshot(screenshot_path)

print("Screenshot saved at:", screenshot_path)

input("Press Enter to close browser...")
driver.quit()
