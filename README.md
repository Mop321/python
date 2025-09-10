# LinkedIn Auto-Connector (Python + Selenium)

This script automates sending **LinkedIn connection requests** for a chosen keyword.

⚠️ **Use responsibly!** LinkedIn may restrict your account if you send too many requests.

---

## Features
- Asks for **email, password, and search keyword** at runtime.
- Logs into LinkedIn automatically.
- Searches profiles by your keyword (e.g., `"HR"`).
- Clicks **Connect** on every profile and confirms sending.
- Keeps scrolling until no more connect buttons are found.

---

## Requirements
- Python 3.x
- Google Chrome installed
- Packages:
  ```bash
  pip install selenium webdriver-manager
