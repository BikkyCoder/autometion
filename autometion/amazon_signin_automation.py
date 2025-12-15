# Download the latest ChromeDriver from https://sites.google.com/chromium.org/driver/
# Place the chromedriver.exe in the same folder as this script or add its path below.
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# Path to ChromeDriver (update if needed)
chromedriver_path = os.path.join(os.getcwd(), 'chromedriver.exe')

chrome_options = Options()
chrome_options.add_argument('--incognito')

# Use Service to specify the chromedriver path
service = Service(executable_path=chromedriver_path)

# Open Chrome in incognito mode
browser = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(browser, 20)

# Go to Amazon home page
browser.get('https://www.amazon.in/')

# Click the 'Sign In' button/link
try:
    sign_in_elem = wait.until(EC.element_to_be_clickable((By.ID, 'nav-link-accountList')))
    sign_in_elem.click()

    # Wait for the phone/email input to be present
    phone_input = wait.until(EC.presence_of_element_located((By.ID, 'ap_email')))
    phone_number = '6378696554'
    phone_input.send_keys(phone_number)

    # Click Continue
    continue_button = browser.find_element(By.ID, 'continue')
    continue_button.click()

    # Wait for the password input
    password_input = wait.until(EC.presence_of_element_located((By.ID, 'ap_password')))
    password = 'dUn1>29Ub0*T'
    password_input.send_keys(password)

    # Click Sign-In
    sign_in_button = browser.find_element(By.ID, 'signInSubmit')
    sign_in_button.click()

    print('Sign-in attempted. Check the browser for results.')
except Exception as e:
    print('Error:', e)
    print('Page source:')
    print(browser.page_source)
    browser.quit()
    raise

# Wait for a while to see the result
time.sleep(10)
# browser.quit()  # Optionally close the browser after automation

# .venv\Scripts\python.exe amazon_signin_automation.py
