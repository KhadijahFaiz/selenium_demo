from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Step 1: Path to your ChromeDriver
driver_path = "C:/chromedriver/chromedriver.exe"  # <-- change to your path

# Step 2: Create a Service object
service = Service(driver_path)

# Step 3: Open Chrome browser
driver = webdriver.Chrome(service=service)

# Step 4: Go to JSONPlaceholder posts page
driver.get("https://jsonplaceholder.typicode.com/posts")
print("Opened JSONPlaceholder Posts page")

# Step 5: Print page title
print("Page title is:", driver.title)

# Step 6: Click on the first post link (simulate checking post)
first_post = driver.find_element(By.TAG_NAME, "a")
first_post.click()
print("Clicked on first post")

# Step 7: Wait 3 seconds to see result
time.sleep(3)

# Step 8: Take screenshot
driver.save_screenshot("post_page.png")
print("Screenshot saved as post_page.png")

# Step 9: Close browser
driver.quit()
print("Browser closed")
