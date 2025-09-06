
import time

from pandas.core.arrays.categorical import contains
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from page_objects.base_page import Base_Page


class Add_User(Base_Page):

    ADMIN_LINK = ("xpath", "//a[contains(@class,'oxd-main-menu-item')]/span[text()='Admin']")
    ADD_USER_BUTTON = ("xpath","(//button[normalize-space()='Add'])[1]")
    USER_ROLE_DROPDOWN =("xpath", "//label[normalize-space()='User Role']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    USER_ROLE_DRP_OPTION_ADMIN = ("xpath", "//div[@role='listbox']//span[text()='Admin']")
    USER_ROLE_DRP_OPTION_ESS =("xpath", "//div[contains(@class,'oxd-select-option') and normalize-space()='ESS']")
    STATUS_DROPDOWN = ("xpath","//label[normalize-space()='Status']/../following-sibling::div//div[contains(@class,'oxd-select-text')]")
    STATUS_DROPDOWN_OPTION_ENABLED = ("xpath", "//div[contains(@class,'oxd-select-option') and normalize-space()='Enabled']")
    STATUS_DROPDOWN_OPTION_DISABLED = ("xpath", "//div[contains(@class,'oxd-select-option') and normalize-space()='Disabled']")
    EMPLOYER_NAME_TEXTFIELD = ("xpath","//label[normalize-space()='Employee Name']/../following-sibling::div//input")
    USERNAME_TEXTFIELD = ("xpath", "//div[@class='oxd-form-row']//div[@class='oxd-grid-2 orangehrm-full-width-grid']//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']")
    PASSWORD_TEXTFIELD = ("xpath","//div[@class='oxd-grid-item oxd-grid-item--gutters user-password-cell']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']")
    CONFIRM_PASSWORD_TEXTFIELD = ("xpath","//div[@class='oxd-grid-item oxd-grid-item--gutters']//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@type='password']")
    SAVE_BUTTON = ("xpath","//button[normalize-space()='Save']")

    def __init__(self, driver):
        super().__init__(driver)

        # Navigate

    def go_to_admin(self):
        self.do_click(self.ADMIN_LINK)

    def click_add_user(self):
        self.do_click(self.ADD_USER_BUTTON)

        # Dropdowns

    def select_user_role(self, role="ESS"):
        self.do_click(self.USER_ROLE_DROPDOWN)
        if role == "Admin":
            self.do_click(self.USER_ROLE_DRP_OPTION_ADMIN)
        else:
            self.do_click(self.USER_ROLE_DRP_OPTION_ESS)

    def select_status(self, status="Enabled"):
        self.do_click(self.STATUS_DROPDOWN)
        if status == "Enabled":
            self.do_click(self.STATUS_DROPDOWN_OPTION_ENABLED)
        else:
            self.do_click(self.STATUS_DROPDOWN_OPTION_DISABLED)

        # Text fields

    def enter_employer_name(self, emp_name):
        self.do_sendkeys(self.EMPLOYER_NAME_TEXTFIELD, emp_name)

    def enter_username(self, username):
        self.do_sendkeys(self.USERNAME_TEXTFIELD, username)

    def enter_password(self, pwd):
        self.do_sendkeys(self.PASSWORD_TEXTFIELD, pwd)

    def enter_confirm_password(self, cpwd):
        self.do_sendkeys(self.CONFIRM_PASSWORD_TEXTFIELD, cpwd)

        # Save

    def click_save(self):
        self.do_click(self.SAVE_BUTTON)

        # High-level workflow

    def add_user(self, emp_name, username, pwd, cpwd, role="ESS", status="Enabled"):
        self.go_to_admin()
        self.click_add_user()
        self.select_user_role(role)
        self.select_status(status)
        self.enter_employer_name(emp_name)
        self.enter_username(username)
        self.enter_password(pwd)
        self.enter_confirm_password(cpwd)
        self.click_save()
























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
