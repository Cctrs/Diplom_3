import pytest
from urls import *
import requests
from datasets import *
from helpers import WebdriverFactory


browsers = ["chrome", "firefox"]

@pytest.fixture(params=browsers)
def driver(request):
    browser_name = request.param
    driver = WebdriverFactory.get_webdriver(browser_name)
    driver.get(main_page_url)
    yield driver
    driver.quit()


@pytest.fixture
def create_user():
    payload = generate_creds_for_registration()
    response = requests.post(registration_url, data=payload)
    return {
        "response" : response,
        "email": payload["email"],
        "password": payload["password"]
    }


@pytest.fixture
def delete_user():
    
    def _delete(access_token):
        headers = {"Authorization": access_token}
        response = requests.delete(user_info_url, headers=headers)
        return response
    return _delete


@pytest.fixture
def create_order():

    def _create(access_token):
        headers = {"Authorization": access_token}
        payload = order_with_correct_ingredients
        response = requests.post(order_url, headers=headers, data = payload)
        return response
    return _create

