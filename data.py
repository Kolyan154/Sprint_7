from datetime import datetime, timedelta
from api.urls import URLs
from utils.generators import generate_random_username, generate_random_password, generate_random_firstname

HTTP_STATUS_CODES = {
    "SUCCESS": 200,
    "CREATED": 201,
    "BAD_REQUEST": 400,
    "NOT_FOUND": 404,
    "CONFLICT": 409
}

class OrderTestData:
    """Тестовые данные для заказов"""
    
    sample_order = {
        "firstName": "Nikolay",
        "lastName": "Ivanov",
        "address": "Mira, 123",
        "metroStation": 7,
        "phone": "+7 900 123 45 67",
        "rentTime": 3,
        "deliveryDate": (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d'),
        "comment": "I can do this all day"
    }
    
    available_colors = [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []]