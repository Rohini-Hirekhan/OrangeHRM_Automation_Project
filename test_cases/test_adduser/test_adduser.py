from page_objects.Admin_module.add_user_page import Add_User
from page_objects.loginPage import LoginPage
from page_objects.Admin_module import add_user_page
from test_cases.base_test import BaseTest
from utilities.readproperties import ReadConfig
from utilities.customLogger import LogGen
from utilities.customScreenshot import take_screenshot
import pytest


class Test_AddUser(BaseTest):
    base_url = ReadConfig.get_application_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()

    logger = LogGen.loggen()

    def test_add_user(self):
        self.logger.info("----Test001 Login ----")
        self.logger.info("----verifying home page title----")

        # Step 1: Login
        self.login = LoginPage(self.driver)
        self.driver.get(self.base_url)
        self.login.do_login(self.username, self.password)

        # Step 2: Go to Add User Page
        add_user = Add_User(self.driver)
        add_user.go_to_admin()
        add_user.click_add_user()

        # Step 3: Fill user details (data can come from config/testdata)
        add_user.select_user_role("ESS")
        add_user.select_status("Enabled")
        add_user.enter_employer_name("Ranga  Akunuri")
        add_user.enter_username("rohini_auto_01")
        add_user.enter_password("Admin@123")
        add_user.enter_confirm_password("Admin@123")

        # Step 4: Save
        add_user.click_save()

        # Step 5: Validation (assertion)
        # Example: After saving, user should be redirected to "System Users" page
        # assert "System Users" in self.driver.page_source, "User not created successfully!"


