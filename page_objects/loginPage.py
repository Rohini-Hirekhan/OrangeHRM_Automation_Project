from selenium import webdriver

from page_objects.base_page import Base_Page


class LoginPage(Base_Page):
    USERNAME_INPUT = ("xpath","//input[@placeholder='Username']")
    PASSWORD_INPUT = ("xpath","//input[@placeholder='Password']")
    LOGIN_BUTTON = ("xpath","//button[normalize-space()='Login']")

    def __init__(self, driver):
        super().__init__(driver)

    def do_login(self,username,password):
        self.do_sendkeys(self.USERNAME_INPUT,username)
        self.do_sendkeys(self.PASSWORD_INPUT,password)
        self.do_click(self.LOGIN_BUTTON)







