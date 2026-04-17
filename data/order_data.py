from datetime import datetime, timedelta


def generate_future_date(days_ahead: int = 1) -> str:
    return (datetime.now() + timedelta(days=days_ahead)).strftime("%Y-%m-%d")


def make_order_payload(color: list[str] | None = None) -> dict:
    payload = {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "Москва, ул. Ленина, 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 1,
        "deliveryDate": generate_future_date(),
        "comment": "Автотест",
    }
    if color is not None:
        payload["color"] = color
    return payload