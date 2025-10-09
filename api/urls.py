class URLs:
    """Класс для хранения всех URL API"""
    
    BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"
    
    # Эндпоинты курьера
    COURIER_CREATE = "/courier"
    COURIER_AUTH = "/courier/login"
    COURIER_DELETE = "/courier/{id}"
    
    # Эндпоинты заказов
    ORDER_CREATE = "/orders"
    ORDER_GET_BY_TRACK = "/orders/track"
    ORDER_GET_ALL = "/orders"
    
    @classmethod
    def get_courier_delete_url(cls, courier_id: int) -> str:
        """Получить URL для удаления курьера"""
        return cls.COURIER_DELETE.format(id=courier_id)