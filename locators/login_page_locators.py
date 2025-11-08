from selenium.webdriver.common.by import By

password_recovery_button = (By.XPATH, '//a[@class="Auth_link__1fOlj" and text()="Восстановить пароль"]')
input_email_for_login = (By.XPATH, '//input[@class="text input__textfield text_type_main-default" and @name="name"]')
input_password_for_login = (By.XPATH, '//input[@class="text input__textfield text_type_main-default" and @name="Пароль"]')
enter_button = (By.XPATH, '//button[@class="button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa"]')