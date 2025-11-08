from locators.personal_account_page_locators import *
from conftest import *
from pages.base_page import BasePage


class PersonalAccountPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_orders_history_button(self):
        self.find_all_elements(lk_buttons)[1].click()

    def click_logout_button(self):
        self.click_element(logout_button)

    def wait_personal_account_page_for_load(self):
        self.wait_element_for_load(save_button)

    def wait_logout_button_to_be_clickable(self):
        self.wait_element_to_be_clickable(logout_button)

    def wait_orders_for_load(self):
        self.wait_element_for_load(order_numbers)

    def get_all_numbers_id_from_history(self):
        all_numbers = []
        elements = self.find_all_elements(order_numbers)
        for number in elements:
            all_numbers.append(number.text)
        return all_numbers