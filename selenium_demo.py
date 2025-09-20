# selenium_demo.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Step 1: Path to ChromeDriver
driver_path = "C:/chromedriver/chromedriver.exe"  # <-- change to your path
service = Service(driver_path)

# Step 2: Open Chrome browser
driver = webdriver.Chrome(service=service)

# Step 3: Go to the test page
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")
print("Opened Add/Remove Elements page")

# Step 4: Find the "Add Element" button
add_button = driver.find_element(By.XPATH, "//button[text()='Add Element']")

# Step 5: Click the button 3 times
for i in range(3):
    add_button.click()
    print(f"Clicked Add Element {i+1} times")
    time.sleep(1)  # wait 1 second between clicks

# Step 6: Verify "Delete" buttons appear
delete_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
print(f"Number of Delete buttons on page: {len(delete_buttons)}")

# Step 7: Take screenshot
driver.save_screenshot("add_remove_screenshot.png")
print("Screenshot saved as add_remove_screenshot.png")

# Step 8: Close browser
driver.quit()
print("Browser closed")
