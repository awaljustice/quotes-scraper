from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/js/")

wait = WebDriverWait(driver, 10)
all_quotes = []

while True:
    # Wait for quotes to load
    quotes = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "quote")))

    # Extract data from each quote block
    for q in quotes:
        text = q.find_element(By.CLASS_NAME, "text").text
        author = q.find_element(By.CLASS_NAME, "author").text
        tags = [t.text for t in q.find_elements(By.CLASS_NAME, "tag")]

        all_quotes.append({
            "quote": text,
            "author": author,
            "tags": ", ".join(tags)
        })

    # Try to go to next page
    try:
        next_btn = driver.find_element(By.CSS_SELECTOR, "li.next > a")
        next_btn.click()
        time.sleep(1)
    except:
        break  # no more pages

driver.quit()

# Save to CSV
df = pd.DataFrame(all_quotes)
df.to_csv("quotes.csv", index=False)

print("Scraping complete! Data saved to quotes.csv")
