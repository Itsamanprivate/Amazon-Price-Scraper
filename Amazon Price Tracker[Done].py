from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time

url = "https://amazon.in"

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
driver.get(url)

wait = WebDriverWait(driver, 10)
time.sleep(2)

search_box = wait.until(EC.element_to_be_clickable((By.ID, "twotabsearchtextbox"))) 
search_box.send_keys("iphone 15")
search_box.submit()

time.sleep(2)
c_url = driver.current_url

product_card = driver.find_elements(By.CSS_SELECTOR, ".s-result-item")

with open("Amazon Price Scrape.csv", "w+", newline='', encoding= "utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "Link"])

    for idx,item in enumerate(product_card, start = 1):
        try:
            tit = item.find_element(By.CSS_SELECTOR, ".a-link-normal h2 span")
            print(f"{tit.text}")

            link = item.find_element(By.CSS_SELECTOR, "a")
            print(f"Link: {link.get_attribute('href')}")

            try:
                pri = item.find_element(By.CSS_SELECTOR, ".a-price-whole").text
                print(f"Price: {pri}")
                print("-" * 50)
            except:
                pri = "N/A"
                print("-" * 50)
        except: 
            continue
        writer.writerow([tit.text, pri, link.get_attribute('href')])

