"""
Фикстуры для тестов API Яндекс Самокат.
Содержит setup/teardown для создания и удаления тестовых данных.
Логика работы с API централизована в пакете api/.
"""

import allure
import pytest

from api.courier_api import (
    build_courier_payload,
    create_courier_and_get_id,
    delete_courier,
    login_courier,
)
from api.order_api import (
    create_order_and_return_track as api_create_order_and_return_track,
    cancel_order,
)


@pytest.fixture
def new_courier_payload():
    """
    Фикстура: готовит payload нового курьера (login, password, firstName)
    и после теста удаляет созданного курьера (если он был создан).
    Используется в тестах, которые сами отправляют POST /courier
    и проверяют статус/тело ответа.
    """
    payload = build_courier_payload()

    with allure.step("Setup: подготовить payload нового курьера"):
        allure.attach(str(payload), name="new_courier_payload (setup)")

    yield payload

    with allure.step("Teardown: удалить курьера, если он был создан"):
        courier_id = login_courier(payload["login"], payload["password"])
        if courier_id is not None:
            delete_courier(courier_id)


@pytest.fixture
def create_courier_and_return_login_password():
    """
    Фикстура: создаёт курьера и возвращает (login, password, first_name).
    После теста удаляет его.
    """
    with allure.step("Setup: создать тестового курьера и вернуть (login, password, firstName)"):
        courier_id, login, password, first_name = create_courier_and_get_id()
        allure.attach(str(courier_id), name="courier_id (setup)")

    yield login, password, first_name

    with allure.step(f"Teardown: удалить тестового курьера с id={courier_id}"):
        delete_courier(courier_id)


@pytest.fixture
def create_courier_and_return_id():
    """
    Фикстура: создаёт нового курьера и возвращает (courier_id, login, password).
    После теста удаляет курьера.
    """
    with allure.step("Setup: создать тестового курьера и получить его id"):
        courier_id, login, password, _ = create_courier_and_get_id()
        allure.attach(str(courier_id), name="courier_id (setup)")

    yield courier_id, login, password

    with allure.step(f"Teardown: удалить тестового курьера с id={courier_id}"):
        delete_courier(courier_id)


@pytest.fixture
def create_order_and_return_track():
    """
    Фикстура: создаёт тестовый заказ и возвращает его track.
    После теста отменяет заказ.
    """
    with allure.step("Setup: создать тестовый заказ и вернуть track"):
        track = api_create_order_and_return_track()
        allure.attach(str(track), name="track (setup)")

    yield track

    with allure.step(f"Teardown: отменить тестовый заказ с track={track}"):
        cancel_order(track)


@pytest.fixture
def order_tracks_cleanup():
    """
    Фикстура-аккумулятор: тест добавляет созданные tracks в список,
    а фикстура в teardown отменяет их все.
    Удобно для параметризованных тестов создания заказа.
    """
    tracks: list = []

    yield tracks

    with allure.step(f"Teardown: отменить созданные заказы ({len(tracks)} шт.)"):
        for track in tracks:
            cancel_order(track)
