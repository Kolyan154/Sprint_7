import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES
from utils.generators import generate_random_username, generate_random_password, generate_random_firstname

class TestCourierRegistration:

    def test_register_courier_successfully(self, prepare_courier_data):
        with allure.step("Регистрация нового курьера и проверка успешного создания"):
            registration_payload = prepare_courier_data[0]

            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=registration_payload
            )

            assert result.status_code == HTTP_STATUS_CODES['CREATED']
            assert result.json() == {"ok": True}

    def test_prevent_duplicate_courier(self, setup_courier):
        with allure.step("Проверка невозможности создания дубликата курьера"):
            registration_payload = setup_courier[0]

            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=registration_payload
            )

            assert result.status_code == HTTP_STATUS_CODES['CONFLICT']

    @pytest.mark.parametrize('test_data', [
        {"password": generate_random_password(), "firstName": generate_random_firstname()},
        {"login": generate_random_username(), "firstName": generate_random_firstname()},
    ])
    def test_validate_required_fields(self, test_data):
        with allure.step("Проверка валидации обязательных полей при регистрации"):
            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=test_data
            )

            assert result.status_code == HTTP_STATUS_CODES['BAD_REQUEST']