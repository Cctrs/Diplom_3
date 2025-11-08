from locators.main_page_locators import *
from conftest import *
from pages.base_page import BasePage


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_main_page_enter_account_button(self):
        self.click_element(enter_account_button)

    def click_main_page_lk_button(self):
        self.find_all_elements(header_buttons)[1].click()

    def click_main_page_orders_feed_button(self):
        self.find_one_element(order_feed_button).click()

    def click_constructor_button(self):
        self.click_element(constructor_button)

    def click_ingredient_item(self):
        self.click_element(ingredient_items)
        
    def click_close_details_modal_button(self):
        self.click_element(details_modal_close_button)

    def click_create_order_button(self):
        self.click_element(create_order_button)

    def wait_details_modal_for_load(self):
        self.wait_element_for_load(details_modal_title)

    def wait_main_page_for_load(self):
        self.wait_element_for_load(enter_account_button)

    def wait_ingredient_modal_to_be_hidden(self):
        self.wait_element_to_disappear(hidden_ingredient_modal)

    def wait_success_modal_for_load(self):
        self.wait_element_for_load(success_modal_text)

    def check_modal_title(self):
        modal_title_text = self.find_one_element(details_modal_title).text
        return modal_title_text
    
    def check_modal_property(self):
        modal_visibilty = self.find_one_element(hidden_ingredient_modal).value_of_css_property('visibility')
        return modal_visibilty

    def check_element_count_value(self):
        ingredient_value = self.find_one_element(count_element).text
        return ingredient_value

    def check_success_modal_text(self):
        success_text = self.find_one_element(success_modal_text).text
        return success_text
    
    def drag_ingredient_to_constructor(self):
        self.drag_item(bun_ingredient_card, basket_constructor)
    