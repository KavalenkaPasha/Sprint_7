from datetime import datetime, timedelta


def generate_future_date(days_ahead: int = 1) -> str:
    return (datetime.now() + timedelta(days=days_ahead)).strftime("%Y-%m-%d")


def make_order_payload(color: list | None = None) -> dict:
    """
    Формирует тело запроса на создание заказа.
    color по умолчанию — пустой список (проверка без указания цвета
    выполняется через передачу []).
    """
    if color is None:
        color = []
    return {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "Москва, ул. Ленина, 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 1,
        "deliveryDate": generate_future_date(),
        "comment": "Автотест",
        "color": color,
    }
