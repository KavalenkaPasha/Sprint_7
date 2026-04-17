"""
Фикстуры для тестов API Яндекс Самокат.
Содержит setup/teardown для создания и удаления тестовых данных.
"""

import allure
import pytest
import requests
from data.order_data import make_order_payload

from urls import CREATE_ORDER_URL
from helpers import (
    register_new_courier_and_return_login_password,
    login_courier,
    delete_courier,
    cancel_order,
)


@pytest.fixture
def create_courier_and_return_login_password():
    with allure.step("Setup: создать тестового курьера и вернуть (login, password, firstName)"):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3, "Не удалось зарегистрировать тестового курьера"

        courier_id = login_courier(courier_data[0], courier_data[1])
        assert courier_id is not None, "Не удалось авторизовать тестового курьера"
        allure.attach(str(courier_id), name="courier_id (setup)")

    yield courier_data

    with allure.step(f"Teardown: удалить тестового курьера с id={courier_id}"):
        delete_courier(courier_id)


@pytest.fixture
def create_courier_and_return_id():
    """
    Фикстура: создаёт нового курьера, возвращает (courier_id, login, password).
    После теста — удаляет курьера.
    """
    with allure.step("Setup: создать тестового курьера и получить его id"):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3, "Не удалось зарегистрировать тестового курьера"
        courier_id = login_courier(courier_data[0], courier_data[1])
        assert courier_id is not None, "Не удалось авторизовать тестового курьера"
        allure.attach(str(courier_id), name="courier_id (setup)")

    yield courier_id, courier_data[0], courier_data[1]

    # Teardown: удаляем курьера
    if courier_id is not None:
        with allure.step(f"Teardown: удалить тестового курьера с id={courier_id}"):
            delete_courier(courier_id)


@pytest.fixture
def create_order_and_return_track():
    with allure.step("Setup: создать тестовый заказ и вернуть track"):
        response = requests.post(CREATE_ORDER_URL, json=make_order_payload())
        allure.attach(str(response.status_code), name="Status code создания заказа (setup)")
        allure.attach(response.text, name="Тело ответа создания заказа (setup)")
        assert response.status_code == 201, "Не удалось создать тестовый заказ"

        track = response.json().get("track")
        assert track is not None, "Ответ не содержит track"
        allure.attach(str(track), name="track (setup)")

    yield track

    with allure.step(f"Teardown: отменить тестовый заказ с track={track}"):
        cancel_order(track)
