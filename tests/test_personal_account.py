import allure
from pages.login_page import *
from pages.main_page import *
from pages.personal_account_page import *


class TestPersonalAccount:

    @allure.title('Проверка возможности перейти по клику на страницу ЛК')
    def test_click_lk_button_redirects_to_lk_page(self, driver, create_user, delete_user):
        
        create_user_response = create_user["response"]
        response_body_text = create_user_response.json()

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        personal_account_page = PersonalAccountPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.add_email(create_user["email"])
        login_page.add_password(create_user["password"])
        login_page.click_enter_button()
        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_lk_button()
        personal_account_page.wait_personal_account_page_for_load()
        current_url = personal_account_page.get_current_url()

        assert current_url == profile_url

        access_token = response_body_text["accessToken"]
        delete_user(access_token)



    @allure.title('Проверка возможности перейти по клику на страницу истории заказов в ЛК')
    def test_click_orders_history_button_redirects_to_orders_history_page(self, driver, create_user, delete_user):

        create_user_response = create_user["response"]
        response_body_text = create_user_response.json()

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        personal_account_page = PersonalAccountPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.add_email(create_user["email"])
        login_page.add_password(create_user["password"])
        login_page.click_enter_button()
        main_page.wait_main_page_for_load()
        main_page.click_main_page_lk_button()
        personal_account_page.wait_personal_account_page_for_load()
        personal_account_page.wait_global_modals_to_disappear()
        personal_account_page.click_orders_history_button()
        current_url = personal_account_page.get_current_url()

        assert current_url == order_history_url

        access_token = response_body_text["accessToken"]
        delete_user(access_token)


    @allure.title('Проверка возможности выйти из аккаунта по клику на "Выход" в ЛК')
    def test_click_logout_button_redirects_to_login_page(self, driver, create_user, delete_user):

        create_user_response = create_user["response"]
        response_body_text = create_user_response.json()

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        personal_account_page = PersonalAccountPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.add_email(create_user["email"])
        login_page.add_password(create_user["password"])
        login_page.click_enter_button()
        main_page.wait_main_page_for_load()
        main_page.click_main_page_lk_button()
        personal_account_page.wait_personal_account_page_for_load()
        personal_account_page.wait_global_modals_to_disappear()
        personal_account_page.wait_logout_button_to_be_clickable()
        personal_account_page.click_logout_button()
        login_page.wait_login_page_for_load()
        current_url = login_page.get_current_url()

        assert current_url == login_url

        access_token = response_body_text["accessToken"]
        delete_user(access_token)


    