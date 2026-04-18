"""
Логические методы для работы с API заказов.
Все функции обёрнуты в @allure.step для наглядного отчёта.
"""

import allure
import requests

from urls import (
    CREATE_ORDER_URL,
    CANCEL_ORDER_URL,
    TRACK_ORDER_URL,
)
from data.order_data import make_order_payload


@allure.step("Создать заказ (POST /api/v1/orders)")
def create_order(payload: dict) -> requests.Response:
    """Отправляет запрос на создание заказа и возвращает объект Response."""
    response = requests.post(CREATE_ORDER_URL, json=payload)
    allure.attach(str(payload), name="Тело запроса на создание заказа")
    allure.attach(str(response.status_code), name="Status code создания заказа")
    allure.attach(response.text, name="Тело ответа создания заказа")
    return response


@allure.step("Создать тестовый заказ и вернуть track")
def create_order_and_return_track(color: list | None = None):
    """
    Создаёт тестовый заказ и возвращает его track.
    Если создать не удалось — возвращает None.
    """
    payload = make_order_payload(color)
    response = create_order(payload)
    if response.status_code == 201:
        return response.json().get("track")
    return None


@allure.step("Отменить заказ с track={track}")
def cancel_order(track) -> None:
    """Отменяет заказ по его track-номеру. Ошибки запроса игнорируются."""
    if track:
        response = requests.put(CANCEL_ORDER_URL, params={"track": track})
        allure.attach(str(response.status_code), name="Status code отмены заказа")
        allure.attach(response.text, name="Тело ответа отмены заказа")


@allure.step("Получить id заказа по track={track}")
def get_order_id_by_track(track):
    """
    Возвращает id заказа по его track-номеру.
    Если заказ не найден или ответ некорректный, возвращает None.
    """
    response = requests.get(TRACK_ORDER_URL, params={"t": track})
    allure.attach(str(response.status_code), name="Status code поиска заказа")
    allure.attach(response.text, name="Тело ответа поиска заказа")

    if response.status_code == 200:
        return response.json().get("order", {}).get("id")
    return None
