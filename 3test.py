from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
driver.maximize_window()


#online shopping title check
if "online shopping" in driver.title:
    print("✅ Pass: Title matched")
else:
    print(f"❌ Fail: got title='{driver.title}' but expected='{"online shopping"}'")
#search box
search_box=driver.find_element(By.NAME,"q")
search_box.send_keys("iphone")
search_box.submit()
time.sleep(3)
if "iphone" in driver.page_source:
    print("✅ Pass: Search returned iphone results")
else:
    print("❌ Fail: Search result did not contain iphone")

#logout
driver.quit()
