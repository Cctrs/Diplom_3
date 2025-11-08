from selenium.webdriver.common.by import By

orders_content_block = (By.XPATH, '//div[@class="OrderFeed_contentBox__3-tWb"]')
order_history_item = (By.XPATH, '//li[@class="OrderHistory_listItem__2x95r mb-6"]')
order_info_modal_text = (By.XPATH, '//p[@class="text text_type_main-medium mb-8"]')
order_history_item_number = (By.XPATH, '//p[@class="text text_type_digits-default"]')
all_time_counter = (By.XPATH, '//div[@class="undefined mb-15"]//p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]')
today_counter = (By.XPATH, '//div[3]/p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]')
order_in_work = (By.XPATH, '//ul[@class="OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi"]/li[last()]')