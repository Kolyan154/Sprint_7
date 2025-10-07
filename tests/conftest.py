import pytest
import requests
import allure
from api.urls import URLs
from utils.generators import generate_random_username, generate_random_password, generate_random_firstname

@pytest.fixture
def setup_courier():
    with allure.step("Генерация случайных данных для курьера"):
        username = generate_random_username()
        secret = generate_random_password()
        name = generate_random_firstname()

        courier_registration_data = {
            "login": username,
            "password": secret,
            "firstName": name
        }

        courier_auth_data = {
            "login": username,
            "password": secret
        }

    with allure.step("Создание тестового курьера через API"):
        response = requests.post(
            f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
            json=courier_registration_data
        )
        assert response.status_code == 201, "Не удалось создать курьера"

    with allure.step("Авторизация курьера для получения ID"):
        auth_response = requests.post(
            f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
            json=courier_auth_data
        )
        assert auth_response.status_code == 200, "Не удалось авторизовать курьера"

    yield [courier_registration_data, courier_auth_data, username, secret]

    with allure.step("Удаление тестового курьера после выполнения теста"):
        courier_identifier = auth_response.json().get("id")
        if courier_identifier:
            delete_url = URLs.get_courier_delete_url(courier_identifier)
            requests.delete(f"{URLs.BASE_URL}{delete_url}")

@pytest.fixture
def prepare_courier_data():
    with allure.step("Генерация данных для нового курьера"):
        username = generate_random_username()
        secret = generate_random_password()
        name = generate_random_firstname()

        registration_payload = {
            "login": username,
            "password": secret,
            "firstName": name
        }

        auth_payload = {
            "login": username,
            "password": secret
        }

    with allure.step("Авторизация курьера для подготовки данных"):
        auth_result = requests.post(
            f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
            json=auth_payload
        )

    yield [registration_payload, auth_payload]

    with allure.step("Очистка тестовых данных курьера"):
        if auth_result.status_code == 200:
            courier_identifier = auth_result.json().get("id")
            if courier_identifier:
                delete_url = URLs.get_courier_delete_url(courier_identifier)
                requests.delete(f"{URLs.BASE_URL}{delete_url}")