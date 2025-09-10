from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

CurrentUser= input("Enter your LinkedIn username or email: ")
CurrentPassword= input("Enter your LinkedIn password: ")
Who = input("Enter the type of people you want to connect with (e.g., HR, Recruiter): ")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    driver.get("https://www.linkedin.com/login")

    username = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    password = driver.find_element(By.ID, "password")

    username.send_keys(CurrentUser)
    password.send_keys(CurrentPassword)

    login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_btn.click()

    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input.search-global-typeahead__input"))
    )

    search_box = driver.find_element(By.CSS_SELECTOR, "input.search-global-typeahead__input")
    search_box.clear()
    search_box.send_keys(Who)
    search_box.send_keys(Keys.RETURN)

    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located((By.TAG_NAME, "body"))
    )
    time.sleep(3)

    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        connect_buttons = driver.find_elements(
            By.XPATH,
            "//button[.//span[contains(@class,'artdeco-button__text') and normalize-space()='התחברות']]"
        )

        if not connect_buttons:
            print("No more connect buttons found.")
            break

        for btn in connect_buttons:
            try:
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
                time.sleep(0.5)
                try:
                    btn.click()
                except Exception:
                    driver.execute_script("arguments[0].click();", btn)

                try:
                    send_without = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((
                            By.XPATH,
                           
                            "//button[.//span[contains(@class,'artdeco-button__text') and (normalize-space()='Send' or normalize-space()='שליחה בלי הערה')]]"
                        ))
                    )
                    send_without.click()
                    print("Connected successfully")
                except Exception as e:
                    print(f"No 'Send' popup or unable to click: {e}")
                time.sleep(1)
            except KeyboardInterrupt:
                print("Process interrupted by user.")
                raise
            except Exception as click_error:
                print(f"Error clicking connect button: {click_error}")

finally:
    driver.quit()
