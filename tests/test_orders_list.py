import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES

class TestOrdersRetrieval:

    def test_retrieve_orders_list(self):
        with allure.step("Отправка GET запроса для получения списка всех заказов"):
            response = requests.get(f"{URLs.BASE_URL}{URLs.ORDER_GET_ALL}")

        with allure.step("Проверка что запрос выполнен успешно"):
            assert response.status_code == HTTP_STATUS_CODES["SUCCESS"]

        with allure.step("Проверка структуры ответа"):
            response_data = response.json()
            assert "orders" in response_data
            assert isinstance(response_data["orders"], list)