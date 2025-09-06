from page_objects.loginPage import LoginPage
from test_cases.base_test import BaseTest
from utilities.readproperties import ReadConfig
from utilities.customLogger import LogGen
from utilities.customScreenshot import take_screenshot
import pytest


class Test_Login(BaseTest):
    base_url = ReadConfig.get_application_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()

    logger = LogGen.loggen()

    @pytest.mark.smoke
    def test_valid_login(self):
        self.logger.info("----Test001 Login ----")
        self.logger.info("----verifying home page title----")

        self.login = LoginPage(self.driver)
        self.driver.get(self.base_url)
        self.login.do_login(self.username,self.password)
        assert "/dashboard/index" in self.driver.current_url,"valid user login"


    def test_invalid_login(self):
        self.login = LoginPage(self.driver)
        self.driver.get(self.base_url)
        self.login.do_login("rohini", "123")

        take_screenshot(self.driver,"test_invalid_login")
        self.logger.info("---home page title is failed-----")

        assert "/dashboard/index" in self.driver.current_url,"invalid login user"


    def test_blank_username_pwd(self):
        self.login = LoginPage(self.driver)
        self.driver.get(self.base_url)
        self.login.do_login(" ", " ")

        take_screenshot(self.driver,"test_blank_fields")
        self.logger.info("---home page title is failed-----")

        assert "/dashboard/index" in self.driver.current_url,"invalid login user"
