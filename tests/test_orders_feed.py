import allure
from pages.main_page import *
from pages.orders_feed_page import *
from pages.login_page import *
from pages.personal_account_page import *
from urls import *


class TestOrderFeed:

    @allure.title('Проверка того, что клик по заказу в ленте заказов открывает модалку с информацией о заказе')
    def test_click_order_history_item_shows_info_modal(self, driver):
         main_page = MainPage(driver)
         orders_page = OrdersPage(driver)
         
         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.click_main_page_orders_feed_button()
         orders_page.wait_orders_page_for_load()
         orders_page.click_order_history_item()
         orders_page.wait_order_modal_for_load()
         
         assert orders_page.check_order_modal_text() == "Cостав"

    
    @allure.title('Проверка того, что заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_order_from_history_exist_in_orders_feed(self, driver, create_user, create_order, delete_user):
        create_user_response = create_user["response"]
        create_user_response_body_text = create_user_response.json()
        access_token = create_user_response_body_text["accessToken"]

        create_order_response = create_order(access_token)
        create_order_response_body_text = create_order_response.json()
        number_id = f"#0{create_order_response_body_text["order"]["number"]}"

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        orders_page = OrdersPage(driver)
        personal_account_page = PersonalAccountPage(driver)

        main_page.wait_main_page_for_load()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.add_email(create_user["email"])
        login_page.add_password(create_user["password"])
        login_page.click_enter_button()
        main_page.wait_main_page_for_load()
        main_page.click_main_page_lk_button()
        main_page.wait_global_modals_to_disappear()
        personal_account_page.wait_personal_account_page_for_load()
        personal_account_page.wait_global_modals_to_disappear()
        personal_account_page.click_orders_history_button()
        personal_account_page.wait_orders_for_load()
        all_id_numbers_from_history = personal_account_page.get_all_numbers_id_from_history()
        main_page.click_main_page_orders_feed_button()
        orders_page.wait_orders_feed_for_load()
        all_id_numbers_from_orders_feed = orders_page.get_all_numbers_id_from_orders_feed()

        assert number_id in all_id_numbers_from_history
        assert number_id in all_id_numbers_from_orders_feed

        delete_user(access_token)


    @allure.title('Проверка того, что при создании нового заказа счётчик "Выполнено за всё время" увеличивается')
    def test_all_time_counter_after_create_order_changes_value(self, driver, create_user, create_order, delete_user):
        create_user_response = create_user["response"]
        create_user_response_body_text = create_user_response.json()
        access_token = create_user_response_body_text["accessToken"]

        main_page = MainPage(driver)
        orders_page = OrdersPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_orders_feed_button()
        orders_page.wait_orders_feed_for_load()
        current_all_time_counter = orders_page.check_order_all_time_counter_value()

        create_order(access_token)

        all_time_counter_after_create_order = orders_page.check_order_all_time_counter_value()

        assert int(all_time_counter_after_create_order) > int(current_all_time_counter)

        delete_user(access_token)

    
    @allure.title('Проверка того, что при создании нового заказа счётчик "Выполнено за сегодня" увеличивается')
    def test_today_counter_after_create_order_changes_value(self, driver, create_user, create_order, delete_user):
        create_user_response = create_user["response"]
        create_user_response_body_text = create_user_response.json()
        access_token = create_user_response_body_text["accessToken"]

        main_page = MainPage(driver)
        orders_page = OrdersPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_orders_feed_button()
        orders_page.wait_orders_feed_for_load()
        current_today_counter = orders_page.check_order_today_counter_value()

        create_order(access_token)

        today_counter_after_create_order = orders_page.check_order_today_counter_value()

        assert int(today_counter_after_create_order) > int(current_today_counter)

        delete_user(access_token)

    
    @allure.title('Проверка того, что после оформления заказа его номер появляется в разделе "В работе"')
    def test_create_order_add_order_number_in_work_status(self, driver, create_user, create_order, delete_user):
        create_user_response = create_user["response"]
        create_user_response_body_text = create_user_response.json()
        access_token = create_user_response_body_text["accessToken"]

        main_page = MainPage(driver)
        orders_page = OrdersPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_orders_feed_button()
        orders_page.wait_orders_feed_for_load()

        create_order_response = create_order(access_token)
        create_order_response_body_text = create_order_response.json()
        number_id = f"0{create_order_response_body_text["order"]["number"]}"

        assert number_id == orders_page.check_order_in_work_value(number_id)

        delete_user(access_token)