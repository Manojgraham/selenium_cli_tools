from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import os
import datetime

# Paths
base_path = "/Users/manojgraham/Documents/testing selenium/test"
screenshot_path = os.path.join(base_path, "screenshots")
os.makedirs(screenshot_path, exist_ok=True)

# Date safe format (no colon)
date_time_now = datetime.datetime.now().strftime("%d-%m-%y_%H-%M-%S")

driver = webdriver.Chrome()
driver.get("https://duckduckgo.com/")

results = []

# --- Test 1: Title Check ---
actual_title = driver.title
expected_title = "DuckDuckGo"

if actual_title == expected_title:
    print("✅ Pass: Title matched")
    screenshot_file = f"title_pass_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "Open DuckDuckGo", "status": "Pass", "screenshot": screenshot_file})
else:
    print(f"❌ Fail: got title='{actual_title}' but expected='{expected_title}'")
    screenshot_file = f"title_fail_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "Open DuckDuckGo", "status": "Fail", "screenshot": screenshot_file})

# --- Test 2: Search Functionality ---
search_box = driver.find_element(By.ID, "searchbox_input")
search_box.send_keys("Selenium")
search_button = driver.find_element(By.XPATH, "//button[@type='submit']")
search_button.click()

# ✅ Wait for first result
first_result = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "(//h2)[1]"))
).text

if "Selenium" in first_result:
    print("✅ Pass: Search returned Selenium results")
    screenshot_file = f"search_pass_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "Search in DuckDuckGo", "status": "Pass", "screenshot": screenshot_file})
else:
    print("❌ Fail: Search result did not contain Selenium")
    screenshot_file = f"search_fail_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "Search in DuckDuckGo", "status": "Fail", "screenshot": screenshot_file})

# --- Test 3: Button Worked? ---
if "Selenium" in driver.page_source:
    print("✅ Pass: Button worked (results appeared)")
    screenshot_file = f"button_pass_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "DuckDuckGo search button", "status": "Pass", "screenshot": screenshot_file})
else:
    print("❌ Fail: Button did not work")
    screenshot_file = f"button_fail_{date_time_now}.png"
    driver.save_screenshot(os.path.join(screenshot_path, screenshot_file))
    results.append({"test_name": "DuckDuckGo search button", "status": "Fail", "screenshot": screenshot_file})

driver.quit()

# --- Save Results to JSON ---
json_file = os.path.join(base_path, "test_results.json")
with open(json_file, "w") as f:
    json.dump({"TestResults": results}, f, indent=4)
print("✅ Results saved to test_results.json")

# --- Build HTML Report ---
report_file = os.path.join(base_path, "test_results.html")
html = """
<html>
<head>
<title>Automation Test Report</title>
<style>
body { font-family: Arial, sans-serif; margin: 20px; }
h1 { color: #333; }
table { width: 100%; border-collapse: collapse; margin-top: 20px; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: center; }
th { background-color: #f2f2f2; }
.pass { background-color: #c8e6c9; }  /* green */
.fail { background-color: #ffcdd2; }  /* red */
img { max-width: 300px; border: 1px solid #ccc; }
</style>
</head>
<body>
<h1>Automation Test Report</h1>
<table>
<tr><th>Test Name</th><th>Status</th><th>Screenshot</th></tr>
"""

for test in results:
    status_class = "pass" if test["status"] == "Pass" else "fail"
    screenshot_html = f"<img src='screenshots/{test['screenshot']}'>" if test.get("screenshot") else "N/A"
    html += f"<tr class='{status_class}'><td>{test['test_name']}</td><td>{test['status']}</td><td>{screenshot_html}</td></tr>"

html += "</table></body></html>"

with open(report_file, "w") as f:
    f.write(html)

print(f"✅ Report generated: {report_file}")