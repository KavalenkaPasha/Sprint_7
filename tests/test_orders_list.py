"""
Тесты на получение списка заказов — GET /api/v1/orders.
"""

import allure
import requests

from urls import GET_ORDERS_URL


@allure.epic("Яндекс.Самокат API")
@allure.feature("Список заказов")
class TestOrdersList:

    @allure.story("Позитивный сценарий: получение списка заказов")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("В теле ответа возвращается список заказов")
    @allure.description(
        "GET /api/v1/orders возвращает 200 и тело с ключом 'orders', содержащим список."
    )
    def test_get_orders_list_returns_orders(self):
        with allure.step("Отправить GET /api/v1/orders"):
            response = requests.get(GET_ORDERS_URL)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text[:2000], name="response_body (обрезано до 2000 символов)")

        with allure.step("Проверить, что код ответа = 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        with allure.step("Проверить, что в теле ответа есть ключ 'orders'"):
            body = response.json()
            assert "orders" in body, "В ответе нет ключа 'orders'"

        with allure.step("Проверить, что 'orders' является списком"):
            assert isinstance(body["orders"], list), "Поле 'orders' должно быть списком"


