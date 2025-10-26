from selenium import webdriver
import time
import datetime
import os
import argparse

parser=argparse.ArgumentParser(description="RECEIVING URL")
parser.add_argument("--url",type=str,help="Url to be tested",required=True)
args=parser.parse_args()
driver=webdriver.Chrome()  #opens chrome
driver.get(args.url)  #navigates to the url provided
driver.maximize_window()
base_path="/Users/manojgraham/Documents/testing selenium/test"
timestamp=datetime.datetime.now().strftime("%d-%m-%y_%H-%M-%S")
screenshot_path = os.path.join(base_path, "screenshots")
report_file = "/Users/manojgraham/Documents/testing_selenium/test/responsivetest.html"
#get the size of the desktop window
size=driver.get_window_size()
driver.save_screenshot(f"{screenshot_path}/desktop_size_{timestamp}.png")
time.sleep(3)
#get the size of the mobile window
driver.set_window_size(375,667)
driver.save_screenshot(f"{screenshot_path}/mobile_size_{timestamp}.png")
time.sleep(3)

# Tablet view (768x1024 iPad size)
driver.set_window_size(768, 1024)
driver.save_screenshot(os.path.join(screenshot_path, "tablet_size.png"))

#build html report
html = f"""
<html>
<head>
<title>Responsive Automation Test Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 20px; }}
h1 {{ color: #333; }}
.container {{ display: flex; gap: 20px; }}
.card {{ border: 1px solid #ccc; padding: 10px; border-radius: 8px; box-shadow: 2px 2px 8px rgba(0,0,0,0.1); }}
img {{ max-width: 350px; border-radius: 6px; }}
</style>
</head>
<body>
<h1>Responsive Automation Test Report</h1>
<p><b>Test Date & Time:</b> {timestamp}</p>

<div class="container">
  <div class="card">
    <h2>Desktop View</h2>
    <img src="screenshots/desktop_size.png" alt="Desktop Screenshot">
  </div>

  <div class="card">
    <h2>Mobile View</h2>
    <img src="screenshots/mobile_size.png" alt="Mobile Screenshot">
  </div>

  <div class="card">
    <h2>Tablet View</h2>
    <img src="screenshots/tablet_size.png" alt="Tablet Screenshot">
  </div>
</div>

</body>
</html>
"""

with open(report_file, "w") as f:
    f.write(html)

print(f"✅ Report generated: {report_file}")   

driver.quit()