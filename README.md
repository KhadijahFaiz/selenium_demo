# Selenium Demo Project

This project contains Selenium WebDriver automation scripts for testing web applications.

## Files

- `selenium_demo.py` - Demonstrates adding and removing elements on a test page
- `selenium_test.py` - Tests navigation to JSONPlaceholder posts page
- `add_remove_screenshot.png` - Screenshot from the add/remove elements demo

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Download ChromeDriver:
   - Download ChromeDriver from [https://chromedriver.chromium.org/](https://chromedriver.chromium.org/)
   - Extract the executable to a folder (e.g., `C:/chromedriver/`)
   - Update the `driver_path` variable in the Python files to point to your ChromeDriver location

## Usage

Run the demo scripts:

```bash
python selenium_demo.py
python selenium_test.py
```

## Requirements

- Python 3.6+
- Chrome browser
- ChromeDriver (compatible with your Chrome version)
- Selenium WebDriver

## Notes

- Make sure to update the `driver_path` variable in both Python files to match your ChromeDriver installation path
- The scripts will take screenshots and save them in the current directory
