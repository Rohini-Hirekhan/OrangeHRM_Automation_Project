# import time
#
# from pandas.core.arrays.categorical import contains
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# import scratchpad
#
#
# def test_login():
#     chrome_options = Options()
#     chrome_options.add_argument("--headless")  # run in headless mode
#     chrome_options.add_argument("--disable-gpu")  # recommended for Windows
#     driver = webdriver.Chrome(options=chrome_options)
#     driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#
#
#     wait=WebDriverWait(driver,10)
#
#     wait.until(EC.presence_of_element_located(("xpath","//input[contains(@placeholder,'sername')]"))).send_keys("Admin")
#     wait.until(EC.presence_of_element_located(("xpath","//input[contains(@placeholder,'assword')]"))).send_keys("admin123")
#     wait.until(EC.element_to_be_clickable(("xpath","//button[normalize-space()='Login']"))).click()
#
#
#     driver.find_element("xpath","//input[contains(@placeholder,'sername')]").send_keys("Admin")
#     driver.find_element("xpath","//input[contains(@placeholder,'assword')]").send_keys("admin123")
#     driver.find_element("xpath","//button[normalize-space()='Login']").click()
#
#     # driver.save_screenshot("scratchpad/rough_sc/login.png")
#
#
#
#
#
#     # assert driver.find_element("tag name", "h6").text == "Dashboard"
#     # assert driver.find_element("class name", "oxd-userdropdown-img").is_displayed()
#     # assert "/dashboard/index" in driver.current_url
#
#
#
#
