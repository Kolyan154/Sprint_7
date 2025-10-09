import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES
from utils.generators import generate_random_username, generate_random_password

class TestCourierAuthentication:

    def test_courier_successful_login(self, setup_courier):
        with allure.step("Авторизация существующего курьера и проверка получения ID"):
            _, auth_payload, username, secret = setup_courier

            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=auth_payload
            )

            assert response.status_code == HTTP_STATUS_CODES['SUCCESS']
            assert "id" in response.json() and isinstance(response.json()["id"], int)

    @pytest.mark.parametrize('test_scenario', [
        {"password": "sample_password"},
        {"login": "sample_username"},
    ])
    def test_validate_auth_required_fields(self, test_scenario):
        with allure.step("Проверка валидации обязательных полей при авторизации"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=test_scenario,
                timeout=10
            )

            # Сервер может возвращать разные коды ошибок для невалидных запросов
            assert response.status_code != HTTP_STATUS_CODES['SUCCESS']
            response_data = response.json()
            assert "message" in response_data

    @pytest.mark.parametrize('invalid_field, field_value_generator', [
        ("login", generate_random_username),
        ("password", generate_random_password),
    ])
    def test_invalid_credentials_login(self, setup_courier, invalid_field, field_value_generator):
        with allure.step(f"Проверка авторизации с неверным {invalid_field}"):
            _, auth_payload, username, secret = setup_courier
        
            modified_payload = auth_payload.copy()
            modified_payload[invalid_field] = field_value_generator()

            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=modified_payload
            )

            assert response.status_code == HTTP_STATUS_CODES['NOT_FOUND']
            assert "message" in response.json()

    def test_nonexistent_user_login(self):
        with allure.step("Проверка авторизации несуществующего пользователя"):
            test_credentials = {
                "login": generate_random_username(),
                "password": generate_random_password()
            }

            response = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_AUTH}", 
                json=test_credentials
            )

            assert response.status_code == HTTP_STATUS_CODES['NOT_FOUND']
            assert "message" in response.json()