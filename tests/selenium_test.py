import os, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait, Select

base = os.environ.get("BASE_URL", "http://localhost:8081")
name = "SeleniumUser" + os.environ.get("BUILD_NUMBER", str(int(time.time())))
email = name.lower() + "@test.com"

opts = Options()
for a in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage"):
    opts.add_argument(a)

driver = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
try:
    driver.get(base)
    assert "VisioSpark" in driver.title, "VisioSpark page did not load"
    driver.find_element(By.ID, "n").send_keys(name)
    driver.find_element(By.ID, "e").send_keys(email)
    Select(driver.find_element(By.ID, "ev")).select_by_visible_text("Hackathon")
    driver.find_element(By.TAG_NAME, "button").click()
    WebDriverWait(driver, 15).until(
        lambda d: name in d.find_element(By.ID, "l").text
    )
    print("PASS: registration " + name + " appears in the Registrations list")
finally:
    driver.quit()
