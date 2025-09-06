import pytest
from selenium import webdriver
# from utilities.report_util import get_html_report_path
from datetime import datetime
import os


@pytest.fixture(scope='class')
def init_driver(request):
    driver=webdriver.Chrome()
    driver.maximize_window()
    request.cls.driver = driver
    yield driver
    driver.quit()



def pytest_configure(config):
    # generate unique folder with date_time
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_dir = f"reports/html_reports/report_{current_time}.html"
    config.option.htmlpath = report_dir
