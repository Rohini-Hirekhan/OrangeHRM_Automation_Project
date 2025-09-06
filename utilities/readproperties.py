import configparser
import os

import configparser
import os

config = configparser.RawConfigParser()
config_path = os.path.join(os.path.dirname(__file__), '../config/config.ini')
config.read(os.path.abspath(config_path))





class ReadConfig():
    @staticmethod
    def get_application_url():
        url = config.get('common_info','base_url')
        return url

    @staticmethod
    def get_username():
        username = config.get('common_info','username')
        return username

    @staticmethod
    def get_password():
        pwd = config.get('common_info','password')
        return pwd