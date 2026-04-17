
import random
import string

import allure
import requests

from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
    CANCEL_ORDER_URL,
    TRACK_ORDER_URL,
)


@allure.step("Сгенерировать случайную строку длиной {length}")
def generate_random_string(length: int = 10) -> str:
    """Генерирует случайную строку из букв нижнего регистра заданной длины."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


@allure.step("Зарегистрировать нового курьера и вернуть [login, password, firstName]")
def register_new_courier_and_return_login_password() -> list:
    """
    Регистрирует нового курьера и возвращает список [login, password, first_name].
    Если регистрация не удалась, возвращает пустой список.
    """
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {"login": login, "password": password, "firstName": first_name}
    response = requests.post(CREATE_COURIER_URL, json=payload)

    allure.attach(str(payload), name="Тело запроса на создание курьера")
    allure.attach(str(response.status_code), name="Status code")
    allure.attach(response.text, name="Тело ответа")

    login_pass = []
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass


@allure.step("Авторизовать курьера с логином {login}")
def login_courier(login: str, password: str) -> int | None:
    """Авторизует курьера и возвращает его id. При ошибке возвращает None."""
    payload = {"login": login, "password": password}
    response = requests.post(LOGIN_COURIER_URL, json=payload)

    allure.attach(str(response.status_code), name="Status code логина")
    allure.attach(response.text, name="Тело ответа логина")

    if response.status_code == 200:
        return response.json().get("id")
    return None


@allure.step("Удалить курьера с id={courier_id}")
def delete_courier(courier_id: int) -> None:
    """Удаляет курьера по его id."""
    if courier_id:
        response = requests.delete(f"{DELETE_COURIER_URL}{courier_id}")
        allure.attach(str(response.status_code), name="Status code удаления курьера")
        allure.attach(response.text, name="Тело ответа удаления курьера")


@allure.step("Отменить заказ с track={track}")
def cancel_order(track: int) -> None:
    """Отменяет заказ по его track-номеру (через params, как указано в задании)."""
    if track:
        response = requests.put(CANCEL_ORDER_URL, params={"track": track})
        allure.attach(str(response.status_code), name="Status code отмены заказа")
        allure.attach(response.text, name="Тело ответа отмены заказа")


@allure.step("Получить id заказа по track={track}")
def get_order_id_by_track(track: int) -> int | None:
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
