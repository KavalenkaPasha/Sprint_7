"""
Единый модуль API-методов для тестов Яндекс.Самоката.

"""

import allure
import requests

from helpers import generate_random_string
from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
    CREATE_ORDER_URL,
    GET_ORDERS_URL,
    ACCEPT_ORDER_URL,
    TRACK_ORDER_URL,
    CANCEL_ORDER_URL,
)
from data.order_data import make_order_payload


# ===========================================================================
# Низкоуровневые API-функции (по одной на endpoint)
# ===========================================================================

# --------------------------- Курьер ---------------------------------------

@allure.step("API: POST /api/v1/courier — создать курьера")
def create_courier(payload: dict) -> requests.Response:
    """Создаёт курьера. Возвращает Response."""
    response = requests.post(CREATE_COURIER_URL, json=payload)
    allure.attach(str(payload), name="request body")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


@allure.step("API: POST /api/v1/courier/login — логин курьера")
def login_courier(payload: dict) -> requests.Response:
    """Логинит курьера. Возвращает Response."""
    response = requests.post(LOGIN_COURIER_URL, json=payload)
    allure.attach(str(payload), name="request body")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


@allure.step("API: DELETE /api/v1/courier/{courier_id} — удалить курьера")
def delete_courier(courier_id) -> requests.Response:
    """Удаляет курьера по id. Если id=None, отправляет запрос без id."""
    url = f"{DELETE_COURIER_URL}{courier_id}" if courier_id is not None else DELETE_COURIER_URL
    response = requests.delete(url)
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


# --------------------------- Заказы ---------------------------------------

@allure.step("API: POST /api/v1/orders — создать заказ")
def create_order(payload: dict) -> requests.Response:
    """Создаёт заказ. Возвращает Response."""
    response = requests.post(CREATE_ORDER_URL, json=payload)
    allure.attach(str(payload), name="request body")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


@allure.step("API: GET /api/v1/orders — получить список заказов")
def get_orders_list() -> requests.Response:
    """Возвращает список заказов."""
    response = requests.get(GET_ORDERS_URL)
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text[:2000], name="response body (truncated)")
    return response


@allure.step("API: PUT /api/v1/orders/accept/{order_id} — принять заказ курьером")
def accept_order(order_id=None, courier_id=None) -> requests.Response:
    """
    Принимает заказ курьером.

    :param order_id: id заказа. Если None — запрос идёт на базовый URL
                     без id (негативный сценарий).
    :param courier_id: id курьера. Если None — параметр courierId
                       не передаётся (негативный сценарий).
    """
    url = f"{ACCEPT_ORDER_URL}{order_id}" if order_id is not None else ACCEPT_ORDER_URL
    params = {"courierId": courier_id} if courier_id is not None else None
    response = requests.put(url, params=params)
    allure.attach(str({"order_id": order_id, "courier_id": courier_id}), name="request params")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


@allure.step("API: GET /api/v1/orders/track — получить заказ по track")
def get_order_by_track(track=None) -> requests.Response:
    """
    Получает заказ по track.

    Если track=None, параметр ``t`` не передаётся (негативный сценарий).
    """
    params = {"t": track} if track is not None else None
    response = requests.get(TRACK_ORDER_URL, params=params)
    allure.attach(str({"t": track}), name="request params")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


@allure.step("API: PUT /api/v1/orders/cancel — отменить заказ по track")
def cancel_order_request(track) -> requests.Response:
    """Низкоуровневая отмена заказа по track — возвращает Response."""
    response = requests.put(CANCEL_ORDER_URL, params={"track": track})
    allure.attach(str({"track": track}), name="request params")
    allure.attach(str(response.status_code), name="status code")
    allure.attach(response.text, name="response body")
    return response


# ===========================================================================
# Вспомогательные функции для фикстур
# ===========================================================================

@allure.step("Сформировать валидный payload нового курьера")
def build_courier_payload() -> dict:
    """Создаёт словарь со случайными login, password, firstName."""
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


@allure.step("Создать курьера и вернуть (courier_id, login, password, first_name)")
def create_courier_and_get_id():
    """
    Регистрирует нового курьера, логинится им и возвращает
    кортеж (courier_id, login, password, first_name).

    Если какой-либо шаг не удался — соответствующие значения будут None.
    """
    payload = build_courier_payload()
    create_response = create_courier(payload)

    if create_response.status_code != 201:
        return None, None, None, None

    login_response = login_courier({
        "login": payload["login"],
        "password": payload["password"],
    })
    courier_id = login_response.json().get("id") if login_response.status_code == 200 else None
    return courier_id, payload["login"], payload["password"], payload["firstName"]


@allure.step("Teardown: безопасно удалить курьера по (login, password)")
def safe_delete_courier_by_credentials(login: str, password: str) -> None:
    """
    Для teardown: логинимся, получаем id, удаляем курьера.
    Если курьера нет — просто выходим. Ошибки HTTP игнорируем.
    """
    login_response = login_courier({"login": login, "password": password})
    if login_response.status_code != 200:
        return
    courier_id = login_response.json().get("id")
    if courier_id is not None:
        delete_courier(courier_id)


@allure.step("Создать тестовый заказ и вернуть track")
def create_order_and_return_track(color=None):
    """
    Создаёт тестовый заказ через :func:`create_order` и возвращает track.
    Если создать не удалось — возвращает None.
    """
    payload = make_order_payload(color)
    response = create_order(payload)
    if response.status_code == 201:
        return response.json().get("track")
    return None


@allure.step("Teardown: отменить заказ с track={track}")
def cancel_order(track) -> None:
    """Безопасная отмена заказа для teardown (ошибки игнорируются)."""
    if track is not None:
        cancel_order_request(track)


@allure.step("Получить id заказа по track={track}")
def get_order_id_by_track(track):
    """Возвращает id заказа по track или None, если заказ не найден."""
    response = get_order_by_track(track)
    if response.status_code == 200:
        return response.json().get("order", {}).get("id")
    return None
