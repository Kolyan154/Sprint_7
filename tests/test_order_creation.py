import pytest
import requests
import allure
from api.urls import URLs
from data import HTTP_STATUS_CODES, OrderTestData

class TestOrderCreation:

    @pytest.mark.parametrize("color_option", [["BLACK"], ["GREY"]])
    def test_create_order_with_single_color(self, color_option):
        with allure.step("Подготовка данных заказа с одним цветом"):
            order_details = OrderTestData.sample_order.copy()
            order_details["color"] = color_option

        with allure.step(f"Отправка POST запроса на создание заказа с цветом {color_option}"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.ORDER_CREATE}", 
                json=order_details
            )

        with allure.step("Проверка успешного создания заказа"):
            assert response.status_code == HTTP_STATUS_CODES["CREATED"]
        
        with allure.step("Проверка что в ответе содержится track номер"):
            response_data = response.json()
            assert "track" in response_data
            assert isinstance(response_data["track"], int)

    def test_create_order_with_both_colors(self):
        with allure.step("Подготовка данных заказа с двумя цветами"):
            order_details = OrderTestData.sample_order.copy()
            order_details["color"] = ["BLACK", "GREY"]

        with allure.step("Отправка POST запроса на создание заказа с двумя цветами"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.ORDER_CREATE}", 
                json=order_details
            )

        with allure.step("Проверка успешного создания заказа"):
            assert response.status_code == HTTP_STATUS_CODES["CREATED"]
        
        with allure.step("Проверка что в ответе содержится track номер"):
            response_data = response.json()
            assert "track" in response_data
            assert isinstance(response_data["track"], int)

    def test_create_order_without_color(self):
        with allure.step("Подготовка данных заказа без указания цвета"):
            order_details = OrderTestData.sample_order.copy()
            order_details["color"] = []

        with allure.step("Отправка POST запроса на создание заказа без цвета"):
            response = requests.post(
                f"{URLs.BASE_URL}{URLs.ORDER_CREATE}", 
                json=order_details
            )

        with allure.step("Проверка успешного создания заказа"):
            assert response.status_code == HTTP_STATUS_CODES["CREATED"]
        
        with allure.step("Проверка что в ответе содержится track номер"):
            response_data = response.json()
            assert "track" in response_data
            assert isinstance(response_data["track"], int)