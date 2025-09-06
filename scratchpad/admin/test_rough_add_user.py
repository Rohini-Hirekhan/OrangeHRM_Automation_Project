
import time

from pandas.core.arrays.categorical import contains
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import scratchpad


def test_login():
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # run in headless mode
    chrome_options.add_argument("--disable-gpu")  # recommended for Windows
    # driver = webdriver.Chrome(options=chrome_options)
    driver=webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()
    wait = WebDriverWait(driver,30)


    wait.until(EC.presence_of_element_located(("xpath","//input[contains(@placeholder,'sername')]"))).send_keys("Admin")
    wait.until(EC.presence_of_element_located(("xpath","//input[contains(@placeholder,'assword')]"))).send_keys("admin123")
    wait.until(EC.element_to_be_clickable(("xpath","//button[normalize-space()='Login']"))).click()

    # driver.find_element("xpath", "//input[contains(@placeholder,'sername')]").send_keys("Admin")
    # driver.find_element("xpath", "//input[contains(@placeholder,'assword')]").send_keys("admin123")
    # driver.find_element("xpath", "//button[normalize-space()='Login']").click()

    # click on ADMIN
    wait.until(EC.element_to_be_clickable(("xpath", "//a[contains(@class,'oxd-main-menu-item')]/span[text()='Admin']"))).click()


    #click on add button
    wait.until(EC.element_to_be_clickable(("xpath","(//button[normalize-space()='Add'])[1]"))).click()

    # click on user role dropdown
    wait.until(EC.element_to_be_clickable(("xpath", "//label[normalize-space()='User Role']/../following-sibling::div//div[contains(@class,'oxd-select-text')]"))).click()

    # click on user role drp option - Admin
    # wait.until(EC.element_to_be_clickable(("xpath", "//div[@role='listbox']//span[text()='Admin']"))).click()

    #  click on user role dropdown
    # wait.until(EC.element_to_be_clickable(("xpath", "//label[normalize-space()='User Role']/../following-sibling::div//div[contains(@class,'oxd-select-text')]"))).click()

    # click on user role drp option- ESS
    wait.until(EC.element_to_be_clickable(("xpath", "//div[contains(@class,'oxd-select-option') and normalize-space()='ESS']"))).click()

    # click on status dropdown
    wait.until(EC.element_to_be_clickable(("xpath","//label[normalize-space()='Status']/../following-sibling::div//div[contains(@class,'oxd-select-text')]"))).click()

    # select status as enable
    wait.until(EC.element_to_be_clickable(("xpath", "//div[contains(@class,'oxd-select-option') and normalize-space()='Enabled']"))).click()




    # click on employer name
    wait.until(EC.presence_of_element_located(("xpath","//label[normalize-space()='Employee Name']/../following-sibling::div//input"))).send_keys("Ranga  Akunuri")
    wait.until(EC.element_to_be_clickable(("xpath","//div[contains(@class,'oxd-autocomplete-option')]//span[text()='Ranga  Akunuri']"))).click()

    # enter username
    wait.until(EC.presence_of_element_located(("xpath", "//div[@class='oxd-form-row']//div[@class='oxd-grid-2 orangehrm-full-width-grid']//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']"))).send_keys("raman@yopmail.com")

    # enter password
    wait.until(EC.presence_of_element_located(("xpath","//div[@class='oxd-grid-item oxd-grid-item--gutters user-password-cell']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']"))).send_keys("Admin123")

    # confirm password field
    wait.until(EC.presence_of_element_located(("xpath","//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']"))).send_keys("Admin123")

    # click on save button
    wait.until(EC.presence_of_element_located(("xpath","//button[normalize-space()='Save']"))).click()
    driver.save_screenshot("scratchpad/rough_sc/add_user.png")
    time.sleep(5)
