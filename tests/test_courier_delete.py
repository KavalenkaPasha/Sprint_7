"""
Тесты на удаление курьера — DELETE /api/v1/courier/{id}.
Дополнительное задание.
"""

import allure
import requests

from urls import DELETE_COURIER_URL
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier


@allure.epic("Яндекс.Самокат API")
@allure.feature("Удаление курьера")
class TestCourierDelete:

    @allure.story("Позитивный сценарий: курьера можно удалить")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Успешное удаление курьера возвращает ok: true")
    @allure.description("DELETE /courier/{id} с валидным id возвращает 200 и ok: true.")
    def test_delete_courier_success(self):
        with allure.step("Создать курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Не удалось создать тестового курьера"

        with allure.step("Получить id курьера через логин"):
            courier_id = login_courier(courier_data[0], courier_data[1])
            assert courier_id is not None, "Не удалось получить id курьера"
            allure.attach(str(courier_id), name="courier_id")

        deleted = False
        try:
            with allure.step(f"Отправить DELETE /api/v1/courier/{courier_id}"):
                response = requests.delete(f"{DELETE_COURIER_URL}{courier_id}")
                allure.attach(str(response.status_code), name="status_code")
                allure.attach(response.text, name="response_body")

            with allure.step("Проверить код ответа"):
                assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

            with allure.step("Проверить тело ответа"):
                assert response.json().get("ok") is True, 'Ожидался ответ {"ok": true}'

            deleted = True
        finally:
            if not deleted:
                with allure.step("Teardown: удалить курьера, если тест упал раньше"):
                    delete_courier(courier_id)


    @allure.story("Негативный сценарий: удаление без id")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Удаление курьера без id возвращает ошибку")
    @allure.description("DELETE /courier/ без указания id возвращает ошибку.")
    def test_delete_courier_without_id(self):
        with allure.step("Отправить DELETE /api/v1/courier/ (без id)"):
            response = requests.delete(DELETE_COURIER_URL)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == "Not Found."

    @allure.story("Негативный сценарий: несуществующий id")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Удаление курьера с несуществующим id возвращает ошибку")
    @allure.description("DELETE /courier/{id} с несуществующим id возвращает 404.")
    def test_delete_courier_with_nonexistent_id(self):
        with allure.step("Отправить DELETE /api/v1/courier/99999999"):
            response = requests.delete(f"{DELETE_COURIER_URL}99999999")
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == "Курьера с таким id нет."
