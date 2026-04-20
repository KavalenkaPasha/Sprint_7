"""
Фикстуры для тестов API Яндекс.Самоката.
"""

import allure
import pytest

from api import (
    build_courier_payload,
    create_courier_and_get_id,
    delete_courier,
    create_order_and_return_track as api_create_order_and_return_track,
    cancel_order,
    safe_delete_courier_by_credentials,
)


@pytest.fixture
def new_courier_payload():
    """
    Готовит payload нового курьера (login, password, firstName).
    После теста удаляет курьера, если он был создан.
    """
    payload = build_courier_payload()

    with allure.step("Setup: подготовить payload нового курьера"):
        allure.attach(str(payload), name="new_courier_payload (setup)")

    yield payload

    with allure.step("Teardown: удалить курьера, если он был создан"):
        safe_delete_courier_by_credentials(payload["login"], payload["password"])


@pytest.fixture
def create_courier_and_return_login_password():
    """
    Создаёт курьера и возвращает (login, password, first_name).
    После теста удаляет его.
    """
    with allure.step("Setup: создать тестового курьера"):
        courier_id, login, password, first_name = create_courier_and_get_id()
        allure.attach(str(courier_id), name="courier_id (setup)")

    yield login, password, first_name

    with allure.step(f"Teardown: удалить тестового курьера с id={courier_id}"):
        delete_courier(courier_id)


@pytest.fixture
def create_courier_and_return_id():
    """
    Создаёт нового курьера и возвращает (courier_id, login, password).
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
    Создаёт тестовый заказ и возвращает его track.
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
    а teardown отменяет их все.
    """
    tracks: list = []

    yield tracks

    with allure.step(f"Teardown: отменить созданные заказы ({len(tracks)} шт.)"):
        for track in tracks:
            cancel_order(track)
