import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

BUSINESS_NAME = os.getenv("BUSINESS_NAME")
TAX_ID = os.getenv("TAX_ID")

def clean_business(name):
    name = name.replace(" ", "")[:4]
    return name.ljust(4, "-")

def clean_tax(tax):
    return "".join(filter(str.isdigit, tax))

BUSINESS_INPUT_VALUE = clean_business(BUSINESS_NAME)
TAX_INPUT_VALUE = clean_tax(TAX_ID)

def run_automation():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    wait = WebDriverWait(driver, 20)

    try:
        # ------------------------------------------
        # 1) OPEN MAIN PAGE
        # ------------------------------------------
        driver.get("https://www.njportal.com/DOR/SBERegistry/")
        print("Opened main page.")

        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(),'Get Started')]")
        )).click()
        print("Clicked Get Started.")

        # ------------------------------------------
        # 2) FILL FORM
        # ------------------------------------------

        wait.until(EC.element_to_be_clickable((By.ID, "Agreed"))).click()
        print("Checkbox clicked.")

        b_field = wait.until(EC.presence_of_element_located((By.ID, "TaPayerName")))
        b_field.clear()
        b_field.send_keys(BUSINESS_INPUT_VALUE)
        print("Business name filled.")

        t_field = wait.until(EC.presence_of_element_located((By.ID, "BusinessId")))
        t_field.clear()
        t_field.send_keys(TAX_INPUT_VALUE)
        print("Tax ID filled.")

        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Continue')]")
        )).click()
        print("Clicked Continue.")

        wait.until(EC.url_contains("/Home"))
        print("Arrived on /Home page.")

        # ------------------------------------------
        # 3) CLICK APPLY BUTTON
        # ------------------------------------------

        apply_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//input[@type='button' and @value='Apply']")
        ))
        apply_btn.click()
        print("Clicked APPLY button.")

        time.sleep(1)

        # ------------------------------------------
        # 4) POPUP APPEARS → CLICK PROCEED
        # ------------------------------------------
        print("Waiting for Proceed popup...")

        proceed_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@name='SBENew' and @value='Proceed']")
        ))
        proceed_btn.click()
        print("Clicked Proceed on popup.")

        print("Successfully moved past PROCEED popup.")

        # ------------------------------------------
        # KEEP BROWSER OPEN
        # ------------------------------------------
        print("Keeping browser open for 90 seconds so you can verify...")
        time.sleep(90)

    except Exception as e:
        print("ERROR:", e)
        driver.save_screenshot("error.png")
        print("Screenshot saved as error.png")
        time.sleep(15)

    finally:
        print("Closing browser now...")
        driver.quit()


if __name__ == "__main__":
    print("Business Name:", BUSINESS_INPUT_VALUE)
    print("Tax ID:", TAX_INPUT_VALUE)
    run_automation()
