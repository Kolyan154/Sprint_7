import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES
from utils.generators import generate_random_username, generate_random_password

class TestCourierAuthentication:

    def test_courier_successful_login(self, setup_courier):
        with allure.step("Получение данных зарегистрированного курьера"):
            _, auth_payload, username, secret = setup_courier

        with allure.step("Отправка POST запроса на авторизацию курьера"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=auth_payload
            )

        with allure.step("Проверка успешной авторизации и получения ID"):
            assert response.status_code == HTTP_STATUS_CODES['SUCCESS']
            assert "id" in response.json() and isinstance(response.json()["id"], int)

    @pytest.mark.parametrize('test_scenario', [
        {"password": "sample_password"},
        {"login": "sample_username"},
    ])
    def test_validate_auth_required_fields(self, test_scenario):
        with allure.step(f"Подготовка данных без одного из обязательных полей: {list(test_scenario.keys())}"):
            pass

        with allure.step("Отправка запроса на авторизацию с неполными данными"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=test_scenario
            )

        with allure.step("Проверка ошибки валидации обязательных полей"):
            assert response.status_code == HTTP_STATUS_CODES['BAD_REQUEST']
            assert "message" in response.json()

    def test_invalid_username_login(self, setup_courier):
        with allure.step("Получение данных существующего курьера"):
            _, auth_payload, username, secret = setup_courier
        
        with allure.step("Изменение логина на неверный"):
            modified_payload = auth_payload.copy()
            modified_payload["login"] = generate_random_username()

        with allure.step("Отправка запроса авторизации с неверным логином"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=modified_payload
            )

        with allure.step("Проверка что система возвращает ошибку аутентификации"):
            assert response.status_code == HTTP_STATUS_CODES['NOT_FOUND']
            assert "message" in response.json()

    def test_invalid_password_login(self, setup_courier):
        with allure.step("Получение данных существующего курьера"):
            _, auth_payload, username, secret = setup_courier
        
        with allure.step("Изменение пароля на неверный"):
            modified_payload = auth_payload.copy()
            modified_payload["password"] = generate_random_password()

        with allure.step("Отправка запроса авторизации с неверным паролем"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=modified_payload
            )

        with allure.step("Проверка что система возвращает ошибку аутентификации"):
            assert response.status_code == HTTP_STATUS_CODES['NOT_FOUND']
            assert "message" in response.json()

    def test_nonexistent_user_login(self):
        with allure.step("Генерация случайных несуществующих учетных данных"):
            test_credentials = {
                "login": generate_random_username(),
                "password": generate_random_password()
            }

        with allure.step("Отправка запроса авторизации с несуществующими данными"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=test_credentials
            )

        with allure.step("Проверка что система возвращает ошибку 'пользователь не найден'"):
            assert response.status_code == HTTP_STATUS_CODES['NOT_FOUND']
            assert "message" in response.json()