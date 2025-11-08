import allure
from pages.password_recovery_page import *
from pages.main_page import *
from pages.login_page import *


class TestPasswordRecovery:

    @allure.title('Проверка перехода на страницу восстановления пароля по кнопке "Восстановить пароль"')
    def test_click_recovery_pass_button_redirects_to_recovery_page(self, driver):
        password_recovery_page = PasswordRecoveryPage(driver)
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.click_login_page_password_recovery_button()
        password_recovery_page.wait_password_recovery_page_for_load()
        current_url = password_recovery_page.get_current_url()

        assert current_url == forgot_password_url


    @allure.title('Проверка перехода на страницу смены пароля по кнопке "Восстановить" при введенной почте')
    def test_click_recovery_button_with_correct_email_redirects_to_change_pass(self, driver):
        password_recovery_page = PasswordRecoveryPage(driver)
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.click_login_page_password_recovery_button()
        password_recovery_page.wait_password_recovery_page_for_load()
        password_recovery_page.add_email('test-mail@test-mail.test')
        password_recovery_page.click_recovery_button()
        password_recovery_page.wait_show_pass_button_for_load()
        current_url = password_recovery_page.get_current_url()


        assert current_url == reset_pasword_url


    @allure.title('Проверка, что клик по кнопке "показать пароль" делает поле активным')
    def test_click_show_pass_button_make_input_field_active(self, driver):
        password_recovery_page = PasswordRecoveryPage(driver)
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.wait_main_page_for_load()
        main_page.wait_global_modals_to_disappear()
        main_page.click_main_page_enter_account_button()
        login_page.wait_login_page_for_load()
        login_page.click_login_page_password_recovery_button()
        password_recovery_page.wait_password_recovery_page_for_load()
        password_recovery_page.add_email('test-mail@test-mail.test')
        password_recovery_page.click_recovery_button()
        password_recovery_page.wait_global_modals_to_disappear()
        password_recovery_page.wait_show_pass_button_for_load()
        password_recovery_page.wait_global_modals_to_disappear()
        password_recovery_page.click_show_pass_button()
        password_recovery_page.wait_until_input_field_active()
        assert "input_status_active" in password_recovery_page.get_input_status()