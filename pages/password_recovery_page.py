from locators.password_recovery_page_locators import *
from conftest import *
from pages.base_page import BasePage


class PasswordRecoveryPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_recovery_button(self):
        self.click_element(recovery_button)

    def click_show_pass_button(self):
        self.click_element(show_pass_button)

    def wait_password_recovery_page_for_load(self):
        self.wait_element_for_load(recovery_button)

    def wait_show_pass_button_for_load(self):
        self.wait_element_for_load(show_pass_button)

    def wait_until_input_field_active(self):
        self.wait_input_to_be_active(input_password_active, "input_status_active")
        
    def add_email(self, email):
        self.send_keys(input_email, email)

    def get_input_status(self):
        input_status = self.find_one_element(input_password_active).get_attribute('class')
        return input_status