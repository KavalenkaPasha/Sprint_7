"""
Тесты на создание заказа — POST /api/v1/orders.
"""

import allure
import pytest
import requests

from urls import CREATE_ORDER_URL
from helpers import cancel_order
from data.order_data import make_order_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Создание заказа")
class TestOrderCreate:

    @allure.story("Позитивный сценарий: создание заказа с разными цветами")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Создание заказа с параметризацией по цвету: [{color}]")
    @allure.description(
        "POST /api/v1/orders с валидным телом создаёт заказ и возвращает track. "
        "Параметризация проверяет все допустимые варианты поля color: "
        "BLACK, GREY, оба цвета одновременно, не указан (None)."
    )
    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="color_BLACK"),
            pytest.param(["GREY"], id="color_GREY"),
            pytest.param(["BLACK", "GREY"], id="color_BLACK_and_GREY"),
            pytest.param(None, id="color_not_specified"),
        ],
    )
    def test_create_order_various_colors(self, color):
        track = None
        try:
            with allure.step(f"Подготовить тело запроса с color={color}"):
                payload = make_order_payload(color)
                allure.attach(str(payload), name="payload")

            with allure.step("Отправить POST /api/v1/orders"):
                response = requests.post(CREATE_ORDER_URL, json=payload)
                allure.attach(str(response.status_code), name="status_code")
                allure.attach(response.text, name="response_body")

            with allure.step("Проверить, что код ответа = 201"):
                assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"

            with allure.step("Проверить, что в теле ответа есть поле 'track'"):
                body = response.json()
                assert "track" in body, 'Ответ не содержит поле "track"'

            with allure.step("Проверить, что 'track' является числом"):
                assert isinstance(body["track"], int), "track должен быть числом"
                track = body["track"]
                allure.attach(str(track), name="track")
        finally:
            if track is not None:
                with allure.step(f"Teardown: отменить заказ с track={track}"):
                    cancel_order(track)
