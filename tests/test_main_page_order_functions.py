import allure
from pages.main_page import *
from pages.orders_feed_page import *
from pages.login_page import *
from urls import *


class TestOrderFunctions:

    @allure.title('Проверка редиректа на главную по клику на "Конструктор"')
    def test_click_constructor_redirects_on_main_page(self, driver):
         main_page = MainPage(driver)
         orders_page = OrdersPage(driver)
         
         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.click_main_page_orders_feed_button()
         orders_page.wait_orders_page_for_load()
         main_page.click_constructor_button()
         main_page.wait_main_page_for_load()
         current_url = main_page.get_current_url()

         assert current_url == main_page_url

              
    @allure.title('Проверка редиректа на страницу заказов по клику на "Лента Заказов"')
    def test_click_orders_redirects_on_orders_page(self, driver):
         main_page = MainPage(driver)
         orders_page = OrdersPage(driver)
         
         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.click_main_page_orders_feed_button()
         orders_page.wait_orders_page_for_load()
         current_url = orders_page.get_current_url()

         assert current_url == orders_feed_url

         
    @allure.title('Проверка, что клик по ингридиенту вызывает модалку "Детали ингредиента"')
    def test_click_ingredient_item_open_details_modal(self, driver):
          main_page = MainPage(driver)

          main_page.wait_main_page_for_load()
          main_page.wait_global_modals_to_disappear()
          main_page.click_ingredient_item()
          main_page.wait_details_modal_for_load()

          assert main_page.check_modal_title() == ingredient_modal_title


    @allure.title('Проверка клик по иконке закрытия закрывает модалку "Детали ингредиента"')
    def test_click_modal_close_button_closes_modal(self, driver):
          main_page = MainPage(driver)

          main_page.wait_main_page_for_load()
          main_page.wait_global_modals_to_disappear()
          main_page.click_ingredient_item()
          main_page.wait_details_modal_for_load()
          main_page.click_close_details_modal_button()
          main_page.wait_ingredient_modal_to_be_hidden()

          assert main_page.check_modal_property() == "hidden"


    @allure.title('Проверка того, что при добавлении ингридиента в заказ увеличивается счетчик ингридиента')
    def test_add_ingredient_to_constructor_raise_count_value(self, driver):
         main_page = MainPage(driver)

         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.drag_ingredient_to_constructor()
         main_page.wait_global_modals_to_disappear()
         
         assert main_page.check_element_count_value() != '0'
         

    @allure.title('Проверка того, что авторизованный пользователь может оформить заказ')
    def test_authorized_user_create_order_successful(self, driver, create_user, delete_user):
         
         create_user_response = create_user["response"]
         response_body_text = create_user_response.json()

         main_page = MainPage(driver)
         login_page = LoginPage(driver)

         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.click_main_page_enter_account_button()
         login_page.wait_login_page_for_load()
         login_page.add_email(create_user["email"])
         login_page.add_password(create_user["password"])
         login_page.click_enter_button()
         main_page.wait_main_page_for_load()
         main_page.wait_global_modals_to_disappear()
         main_page.drag_ingredient_to_constructor()
         main_page.click_create_order_button()
         main_page.wait_success_modal_for_load()
         
         assert main_page.check_success_modal_text() == success_modal_text_for_check

         access_token = response_body_text["accessToken"]
         delete_user(access_token)


     