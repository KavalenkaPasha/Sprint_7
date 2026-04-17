"""
Тесты на принятие заказа — PUT /api/v1/orders/accept/{id}.
Дополнительное задание.
"""

import allure
import requests

from urls import ACCEPT_ORDER_URL
from helpers import get_order_id_by_track


@allure.epic("Яндекс.Самокат API")
@allure.feature("Принятие заказа")
class TestOrderAccept:

    @allure.story("Позитивный сценарий: курьер успешно принимает заказ")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Успешное принятие заказа возвращает ok: true")
    @allure.description(
        "PUT /orders/accept/{orderId}?courierId={courierId} с валидными данными возвращает 200."
    )
    def test_accept_order_success(self, create_courier_and_return_id, create_order_and_return_track):
        with allure.step("Получить courier_id и track из фикстур"):
            courier_id, _, _ = create_courier_and_return_id
            track = create_order_and_return_track
            allure.attach(str(courier_id), name="courier_id")
            allure.attach(str(track), name="track")

        with allure.step("Получить order_id по track"):
            # Чтобы принять заказ, нужен id заказа (не track).
            order_id = get_order_id_by_track(track)
            assert order_id is not None, "Не удалось получить id заказа по track"
            allure.attach(str(order_id), name="order_id")

        with allure.step(f"Отправить PUT /orders/accept/{{order_id}}?courierId={{courier_id}}"):
            response = requests.put(
                f"{ACCEPT_ORDER_URL}{order_id}",
                params={"courierId": courier_id}
            )
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        with allure.step('Проверить тело ответа {"ok": true}'):
            assert response.json().get("ok") is True, 'Ожидался ответ {"ok": true}'

    @allure.story("Негативный сценарий: нет orderId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа без id заказа возвращает ошибку")
    @allure.description("PUT /orders/accept/ без orderId возвращает ошибку.")
    def test_accept_order_without_order_id(self, create_courier_and_return_id):
        with allure.step("Получить courier_id из фикстуры"):
            courier_id = create_courier_and_return_id[0]
            allure.attach(str(courier_id), name="courier_id")

        with allure.step("Отправить PUT /orders/accept/ без orderId"):
            response = requests.put(
                ACCEPT_ORDER_URL,
                params={"courierId": courier_id}
            )
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == "Not Found."

    @allure.story("Негативный сценарий: неверный courierId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа с неверным id курьера возвращает ошибку")
    @allure.description("Если передать несуществующий courierId, вернётся ошибка 404.")
    def test_accept_order_with_invalid_courier_id(self, create_order_and_return_track):
        with allure.step("Получить track из фикстуры"):
            track = create_order_and_return_track
            allure.attach(str(track), name="track")

        with allure.step("Получить order_id по track"):
            order_id = get_order_id_by_track(track)
            assert order_id is not None, "Не удалось получить id заказа по track"
            allure.attach(str(order_id), name="order_id")

        with allure.step("Отправить PUT /orders/accept/{order_id}?courierId=999999999"):
            response = requests.put(
                f"{ACCEPT_ORDER_URL}{order_id}",
                params={"courierId": 999999999}
            )
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == "Курьера с таким id не существует"

    @allure.story("Негативный сценарий: неверный orderId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа с неверным id заказа возвращает ошибку")
    @allure.description("Если передать несуществующий orderId, вернётся ошибка 404.")
    def test_accept_order_with_invalid_order_id(self, create_courier_and_return_id):
        with allure.step("Получить courier_id из фикстуры"):
            courier_id, _, _ = create_courier_and_return_id
            allure.attach(str(courier_id), name="courier_id")

        with allure.step("Отправить PUT /orders/accept/999999999?courierId={courier_id}"):
            response = requests.put(
                f"{ACCEPT_ORDER_URL}999999999",
                params={"courierId": courier_id}
            )
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == "Заказа с таким id не существует"


    @allure.story("Негативный сценарий: нельзя принять заказ без courierId")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Принятие заказа без courierId возвращает ошибку")
    @allure.description("PUT /orders/accept/{orderId} без courierId должен вернуть ошибку.")
    def test_accept_order_without_courier_id(self, create_order_and_return_track):
        with allure.step("Получить orderId по track"):
            track = create_order_and_return_track
            allure.attach(str(track), name="track")
            order_id = get_order_id_by_track(track)
            assert order_id is not None, "Не удалось получить id заказа по track"
            allure.attach(str(order_id), name="order_id")

        with allure.step("Отправить запрос без courierId"):
            response = requests.put(f"{ACCEPT_ORDER_URL}{order_id}")
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить код ответа"):
            assert response.status_code == 400

        with allure.step("Проверить сообщение об ошибке"):
            message = response.json().get("message", "").lower()
            assert "недостаточно данных" in message
