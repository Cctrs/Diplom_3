from locators.login_page_locators import *
from conftest import *
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def wait_login_page_for_load(self):
        self.wait_element_for_load(password_recovery_button)

    def click_login_page_password_recovery_button(self):
        self.click_element(password_recovery_button)

    def click_enter_button(self):
        self.click_element(enter_button)

    def add_email(self, email):
        self.send_keys(input_email_for_login, email)

    def add_password(self, password):
        self.send_keys(input_password_for_login, password)

