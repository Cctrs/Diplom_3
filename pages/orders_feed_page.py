from locators.orders_feed_page_locators import *
from conftest import *
from pages.base_page import BasePage


class OrdersPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def click_order_history_item(self):
        self.click_element(order_history_item)

    def wait_orders_page_for_load(self):
        self.wait_element_for_load(orders_content_block)
    
    def wait_order_modal_for_load(self):
        self.wait_element_for_load(order_info_modal_text)

    def wait_orders_feed_for_load(self):
        self.wait_element_for_load(order_history_item_number)

    def check_order_modal_text(self):
        order_text = self.find_one_element(order_info_modal_text).text
        return order_text
    
    def check_order_all_time_counter_value(self):
        all_time_counter_value = self.find_one_element(all_time_counter).text
        return all_time_counter_value
    
    def check_order_today_counter_value(self):
        today_counter_value = self.find_one_element(today_counter).text
        return today_counter_value
    
    def check_order_in_work_value(self, expected_text):
        self.wait_text_to_appear(order_in_work, expected_text)
        order_in_work_number = self.find_one_element(order_in_work).text
        return order_in_work_number
    
    def get_all_numbers_id_from_orders_feed(self):
        all_numbers = []
        elements = self.find_all_elements(order_history_item_number)
        for number in elements:
            all_numbers.append(number.text)
        return all_numbers