import subprocess
import os

# Path to Chrome executable (update if Chrome is installed elsewhere)
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Check if Chrome exists at the default path
if not os.path.exists(chrome_path):
    chrome_path = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

if not os.path.exists(chrome_path):
    raise FileNotFoundError("Google Chrome not found at the default locations.")

# URL to open in incognito mode
url = "https://www.amazon.in/"

# Open Chrome in incognito mode with Amazon
subprocess.Popen([chrome_path, "--incognito", url])
