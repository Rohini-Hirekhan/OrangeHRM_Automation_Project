import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://apiscanner.bugdazz.com/login")
driver.maximize_window()


driver.find_element("xpath","//input[@placeholder='Username']").send_keys("pushkar.kadadi@securelayer7.net")
driver.find_element("xpath","//input[@placeholder='Password']").send_keys("admin@123")

driver.find_element("xpath","//button[normalize-space()='Login']").click()

time.sleep(4)

# wait for new scan button
wait = WebDriverWait(driver, 10)
new_scan = wait.until(EC.element_to_be_clickable(("xpath", "//a[contains(@class,'nav-link') and normalize-space()='New Scan']")))
driver.execute_script("arguments[0].click();", new_scan)   # JS click

driver.find_element("xpath","//div[@class='row equal-height screen-height']//div[2]//div[1]//div[1]//a[1]//div[1]//div[2]//p[1]").click()
time.sleep(8)