"""
Модуль с URL-адресами API сервиса Яндекс Самокат.
"""

BASE_URL = "https://qa-scooter.praktikum-services.ru"

# Эндпоинты курьера
CREATE_COURIER_URL = f"{BASE_URL}/api/v1/courier"
LOGIN_COURIER_URL = f"{BASE_URL}/api/v1/courier/login"
DELETE_COURIER_URL = f"{BASE_URL}/api/v1/courier/"  # + {id}

# Эндпоинты заказов
CREATE_ORDER_URL = f"{BASE_URL}/api/v1/orders"
GET_ORDERS_URL = f"{BASE_URL}/api/v1/orders"
ACCEPT_ORDER_URL = f"{BASE_URL}/api/v1/orders/accept/"  # + {id}?courierId={courierId}
TRACK_ORDER_URL = f"{BASE_URL}/api/v1/orders/track"
CANCEL_ORDER_URL = f"{BASE_URL}/api/v1/orders/cancel"
