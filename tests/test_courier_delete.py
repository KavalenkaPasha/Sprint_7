"""
Тесты на удаление курьера — DELETE /api/v1/courier/{id}.
Дополнительное задание.
"""

import allure

from api import delete_courier
from data.messages import COURIER_ID_NOT_FOUND, COURIER_NOT_FOUND


@allure.epic("Яндекс.Самокат API")
@allure.feature("Удаление курьера")
class TestCourierDelete:

    @allure.story("Позитивный сценарий: курьера можно удалить")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Успешное удаление курьера возвращает ok: true")
    @allure.description("DELETE /courier/{id} с валидным id возвращает 200 и ok: true.")
    def test_delete_courier_success(self, create_courier_and_return_id):
        with allure.step("Получить courier_id из фикстуры"):
            courier_id, _, _ = create_courier_and_return_id

        with allure.step(f"Отправить DELETE /api/v1/courier/{courier_id}"):
            response = delete_courier(courier_id)

        with allure.step("Проверить код ответа"):
            assert response.status_code == 200, (
                f"Ожидался код 200, получен {response.status_code}"
            )

        with allure.step("Проверить тело ответа"):
            assert response.json().get("ok") is True, 'Ожидался ответ {"ok": true}'

    @allure.story("Негативный сценарий: удаление без id")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Удаление курьера без id возвращает ошибку")
    @allure.description(
        "DELETE /courier/ без указания id возвращает 404 и сообщение "
        f'"{COURIER_NOT_FOUND}" (ответ роутера на отсутствие пути).'
    )
    def test_delete_courier_without_id(self):
        with allure.step("Отправить DELETE /api/v1/courier/ (без id)"):
            response = delete_courier(None)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_NOT_FOUND, (
                f'Ожидалось сообщение "{COURIER_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: несуществующий id")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Удаление курьера с несуществующим id возвращает ошибку")
    @allure.description(
        "DELETE /courier/{id} с несуществующим id возвращает 404 и сообщение "
        f'"{COURIER_ID_NOT_FOUND}".'
    )
    def test_delete_courier_with_nonexistent_id(self):
        with allure.step("Отправить DELETE /api/v1/courier/99999999"):
            response = delete_courier(99999999)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_ID_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_ID_NOT_FOUND, (
                f'Ожидалось сообщение "{COURIER_ID_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )
