from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Base_Page:

    def __init__(self,driver):
        self.driver=driver

    def do_sendkeys(self,locator,text):
        WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator)).send_keys(text)

    def do_click(self,locator):
        WebDriverWait(self.driver,20).until(EC.visibility_of_element_located(locator)).click()

