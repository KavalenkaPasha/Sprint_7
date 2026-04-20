"""
Тесты на получение заказа по его номеру — GET /api/v1/orders/track.
Дополнительное задание.
"""

import allure

from api import get_order_by_track
from data.messages import (
    ORDER_NOT_ENOUGH_DATA_SEARCH,
    ORDER_NOT_FOUND_BY_TRACK,
)


@allure.epic("Яндекс.Самокат API")
@allure.feature("Получение заказа по номеру")
class TestOrderTrack:

    @allure.story("Позитивный сценарий: получение заказа по track")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Успешный запрос возвращает объект с заказом")
    @allure.description(
        "GET /orders/track?t={track} с валидным track возвращает 200 и объект заказа."
    )
    def test_get_order_by_track_success(self, create_order_and_return_track):
        with allure.step("Получить track из фикстуры"):
            track = create_order_and_return_track

        with allure.step(f"Отправить GET /api/v1/orders/track?t={track}"):
            response = get_order_by_track(track)

        with allure.step("Проверить, что код ответа = 200"):
            assert response.status_code == 200, (
                f"Ожидался код 200, получен {response.status_code}"
            )

        with allure.step("Проверить, что тело ответа содержит ключ 'order'"):
            body = response.json()
            assert "order" in body, 'Ответ не содержит ключ "order"'

        with allure.step("Проверить, что track в ответе совпадает с запрошенным"):
            assert body["order"]["track"] == track, (
                "Track в ответе не совпадает с запрошенным"
            )

    @allure.story("Негативный сценарий: запрос без track")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Запрос без номера заказа возвращает ошибку")
    @allure.description(
        "GET /orders/track без параметра t возвращает 400 и сообщение "
        f'"{ORDER_NOT_ENOUGH_DATA_SEARCH}".'
    )
    def test_get_order_by_track_without_number(self):
        with allure.step("Отправить GET /api/v1/orders/track без параметра t"):
            response = get_order_by_track(None)

        with allure.step("Проверить, что код ответа = 400"):
            assert response.status_code == 400, (
                f"Ожидался код 400, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{ORDER_NOT_ENOUGH_DATA_SEARCH}"'
        ):
            body = response.json()
            assert body.get("message") == ORDER_NOT_ENOUGH_DATA_SEARCH, (
                f'Ожидалось сообщение "{ORDER_NOT_ENOUGH_DATA_SEARCH}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: несуществующий track")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Запрос с несуществующим номером заказа возвращает ошибку")
    @allure.description(
        "GET /orders/track?t=999999999 возвращает 404 и сообщение "
        f'"{ORDER_NOT_FOUND_BY_TRACK}".'
    )
    def test_get_order_by_track_not_found(self):
        with allure.step("Отправить GET /api/v1/orders/track?t=999999999"):
            response = get_order_by_track(999999999)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{ORDER_NOT_FOUND_BY_TRACK}"'
        ):
            body = response.json()
            assert body.get("message") == ORDER_NOT_FOUND_BY_TRACK, (
                f'Ожидалось сообщение "{ORDER_NOT_FOUND_BY_TRACK}", '
                f'получено "{body.get("message")}"'
            )
