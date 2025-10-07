import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES
from utils.generators import generate_random_username, generate_random_password, generate_random_firstname

class TestCourierRegistration:

    def test_register_courier_successfully(self, prepare_courier_data):
        with allure.step("Подготовка данных для регистрации курьера"):
            registration_payload = prepare_courier_data[0]

        with allure.step("Отправка POST запроса на создание курьера"):
            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=registration_payload
            )

        with allure.step("Проверка успешного создания курьера"):
            assert result.status_code == HTTP_STATUS_CODES['CREATED']
            assert result.json() == {"ok": True}

    def test_prevent_duplicate_courier(self, setup_courier):
        with allure.step("Получение данных существующего курьера"):
            registration_payload = setup_courier[0]

        with allure.step("Попытка создания дубликата курьера с теми же данными"):
            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=registration_payload
            )

        with allure.step("Проверка что система возвращает ошибку конфликта"):
            assert result.status_code == HTTP_STATUS_CODES['CONFLICT']

    @pytest.mark.parametrize('test_data', [
        {"password": generate_random_password(), "firstName": generate_random_firstname()},
        {"login": generate_random_username(), "firstName": generate_random_firstname()},
    ])
    def test_validate_required_fields(self, test_data):
        with allure.step(f"Подготовка данных без обязательного поля: {list(test_data.keys())}"):
            pass

        with allure.step("Отправка запроса с неполными данными"):
            result = requests.post(
                f"{URLs.BASE_URL}{URLs.COURIER_CREATE}", 
                json=test_data
            )

        with allure.step("Проверка что система возвращает ошибку валидации"):
            assert result.status_code == HTTP_STATUS_CODES['BAD_REQUEST']