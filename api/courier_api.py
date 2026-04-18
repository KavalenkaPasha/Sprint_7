"""
Логические методы для работы с API курьера.
Все функции обёрнуты в @allure.step для наглядного отчёта.
"""

import allure
import requests

from helpers import generate_random_string
from urls import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    DELETE_COURIER_URL,
)


@allure.step("Сформировать валидный payload нового курьера (login, password, firstName)")
def build_courier_payload() -> dict:
    """Создаёт словарь с уникальными login, password, firstName."""
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


@allure.step("Зарегистрировать нового курьера (POST /api/v1/courier)")
def create_courier(payload: dict) -> requests.Response:
    """Отправляет запрос на создание курьера и возвращает объект Response."""
    response = requests.post(CREATE_COURIER_URL, json=payload)
    allure.attach(str(payload), name="Тело запроса на создание курьера")
    allure.attach(str(response.status_code), name="Status code")
    allure.attach(response.text, name="Тело ответа")
    return response


@allure.step("Зарегистрировать нового курьера и вернуть [login, password, firstName]")
def register_new_courier_and_return_login_password() -> list:
    """
    Регистрирует нового курьера и возвращает список [login, password, first_name].
    Если регистрация не удалась, возвращает пустой список.
    """
    payload = build_courier_payload()
    response = create_courier(payload)

    login_pass = []
    if response.status_code == 201:
        login_pass.append(payload["login"])
        login_pass.append(payload["password"])
        login_pass.append(payload["firstName"])

    return login_pass


@allure.step("Авторизовать курьера с логином {login}")
def login_courier(login: str, password: str):
    """Авторизует курьера и возвращает его id. При ошибке возвращает None."""
    payload = {"login": login, "password": password}
    response = requests.post(LOGIN_COURIER_URL, json=payload)

    allure.attach(str(response.status_code), name="Status code логина")
    allure.attach(response.text, name="Тело ответа логина")

    if response.status_code == 200:
        return response.json().get("id")
    return None


@allure.step("Удалить курьера с id={courier_id}")
def delete_courier(courier_id) -> None:
    """Удаляет курьера по его id. Ошибки запроса игнорируются (для teardown)."""
    if courier_id:
        response = requests.delete(f"{DELETE_COURIER_URL}{courier_id}")
        allure.attach(str(response.status_code), name="Status code удаления курьера")
        allure.attach(response.text, name="Тело ответа удаления курьера")


@allure.step("Создать курьера и вернуть (courier_id, login, password, first_name)")
def create_courier_and_get_id():
    """
    Централизованная логика: регистрирует курьера, логинится и возвращает
    кортеж (courier_id, login, password, first_name).
    Если регистрация или логин не удались — соответствующие поля будут None.
    """
    courier_data = register_new_courier_and_return_login_password()
    if len(courier_data) != 3:
        return None, None, None, None

    login, password, first_name = courier_data
    courier_id = login_courier(login, password)
    return courier_id, login, password, first_name
