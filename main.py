from time import time , sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

five_minutes = 60 * 5
seconds_to_wait = 5
URL = "https://example.com/cookieclicker"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(URL)

sleep(3)


language_select = driver.find_element(By.ID, "langSelect-EN")
language_select.click()

sleep(2)

# Dismiss cookie consent banner if present
try:
    cookie_consent = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.cc_btn_accept_all"))
    )
    cookie_consent.click()
    sleep(1)
except:
    pass  # Banner not found or already dismissed

sleep(2)

big_cookie = driver.find_element(By.ID, "bigCookie")

timeout_end = time() + five_minutes  # Run for 5 minutes
upgrade_check_time = time() + seconds_to_wait

while time() < timeout_end:
    big_cookie.click()
    
    if time() > upgrade_check_time:
        # Check for upgrades every 5 seconds
        available_upgrades = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='product']")
        for upgrade in available_upgrades[::-1]:  # Start from the most expensive
            if "enabled" in upgrade.get_attribute("class"):
                print(upgrade.get_attribute("id"), "purchased")
                upgrade.click()
                break
        
        upgrade_check_time = time() + seconds_to_wait  # Reset timer

    
cookies = driver.find_element(By.ID, "cookies").text
cookies_count = int(cookies.split(" ")[0].replace(",", ""))
cookies_per_second = float(cookies.split("\n")[1].split(": ")[1].replace(",", ""))    
print("cookies count:", cookies_count)
print("cookies per second:", cookies_per_second)

driver.quit()