"""
Тесты на принятие заказа — PUT /api/v1/orders/accept/{id}.
Дополнительное задание.
"""

import allure

from api import accept_order, get_order_id_by_track
from data.messages import (
    ORDER_ACCEPT_NOT_FOUND,
    ORDER_COURIER_ID_NOT_EXISTS,
    ORDER_ID_NOT_EXISTS,
    ORDER_NOT_ENOUGH_DATA_SEARCH,
)


@allure.epic("Яндекс.Самокат API")
@allure.feature("Принятие заказа")
class TestOrderAccept:

    @allure.story("Позитивный сценарий: курьер успешно принимает заказ")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Успешное принятие заказа возвращает ok: true")
    @allure.description(
        "PUT /orders/accept/{orderId}?courierId={courierId} с валидными данными возвращает 200."
    )
    def test_accept_order_success(
        self, create_courier_and_return_id, create_order_and_return_track
    ):
        with allure.step("Получить courier_id и track из фикстур"):
            courier_id, _, _ = create_courier_and_return_id
            track = create_order_and_return_track

        with allure.step("Получить order_id по track"):
            # Чтобы принять заказ, нужен id заказа (не track).
            order_id = get_order_id_by_track(track)

        with allure.step(f"Отправить PUT /orders/accept/{order_id}?courierId={courier_id}"):
            response = accept_order(order_id=order_id, courier_id=courier_id)

        with allure.step("Проверить, что код ответа = 200"):
            assert response.status_code == 200, (
                f"Ожидался код 200, получен {response.status_code}"
            )

        with allure.step('Проверить тело ответа {"ok": true}'):
            assert response.json().get("ok") is True, 'Ожидался ответ {"ok": true}'

    @allure.story("Негативный сценарий: нет orderId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа без id заказа возвращает ошибку")
    @allure.description(
        "PUT /orders/accept/ без orderId возвращает 404 и сообщение "
        f'"{ORDER_ACCEPT_NOT_FOUND}" (ответ роутера на отсутствие пути).'
    )
    def test_accept_order_without_order_id(self, create_courier_and_return_id):
        with allure.step("Получить courier_id из фикстуры"):
            courier_id = create_courier_and_return_id[0]

        with allure.step("Отправить PUT /orders/accept/ без orderId"):
            response = accept_order(order_id=None, courier_id=courier_id)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{ORDER_ACCEPT_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == ORDER_ACCEPT_NOT_FOUND, (
                f'Ожидалось сообщение "{ORDER_ACCEPT_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: неверный courierId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа с неверным id курьера возвращает ошибку")
    @allure.description(
        "Если передать несуществующий courierId, вернётся 404 и сообщение "
        f'"{ORDER_COURIER_ID_NOT_EXISTS}".'
    )
    def test_accept_order_with_invalid_courier_id(self, create_order_and_return_track):
        with allure.step("Получить track из фикстуры"):
            track = create_order_and_return_track

        with allure.step("Получить order_id по track"):
            order_id = get_order_id_by_track(track)

        with allure.step("Отправить PUT /orders/accept/{order_id}?courierId=999999999"):
            response = accept_order(order_id=order_id, courier_id=999999999)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{ORDER_COURIER_ID_NOT_EXISTS}"'
        ):
            body = response.json()
            assert body.get("message") == ORDER_COURIER_ID_NOT_EXISTS, (
                f'Ожидалось сообщение "{ORDER_COURIER_ID_NOT_EXISTS}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: неверный orderId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа с неверным id заказа возвращает ошибку")
    @allure.description(
        "Если передать несуществующий orderId, вернётся 404 и сообщение "
        f'"{ORDER_ID_NOT_EXISTS}".'
    )
    def test_accept_order_with_invalid_order_id(self, create_courier_and_return_id):
        with allure.step("Получить courier_id из фикстуры"):
            courier_id, _, _ = create_courier_and_return_id

        with allure.step("Отправить PUT /orders/accept/999999999?courierId={courier_id}"):
            response = accept_order(order_id=999999999, courier_id=courier_id)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{ORDER_ID_NOT_EXISTS}"'
        ):
            body = response.json()
            assert body.get("message") == ORDER_ID_NOT_EXISTS, (
                f'Ожидалось сообщение "{ORDER_ID_NOT_EXISTS}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: нельзя принять заказ без courierId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа без courierId возвращает ошибку")
    @allure.description(
        "PUT /orders/accept/{orderId} без courierId возвращает 400 и сообщение "
        f'"{ORDER_NOT_ENOUGH_DATA_SEARCH}".'
    )
    def test_accept_order_without_courier_id(self, create_order_and_return_track):
        with allure.step("Получить orderId по track"):
            track = create_order_and_return_track
            order_id = get_order_id_by_track(track)

        with allure.step("Отправить запрос без courierId"):
            response = accept_order(order_id=order_id, courier_id=None)

        with allure.step("Проверить код ответа"):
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
