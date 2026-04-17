"""
Тесты на создание курьера — POST /api/v1/courier.
"""

import allure
import requests
import pytest

from urls import CREATE_COURIER_URL
from helpers import generate_random_string, login_courier, delete_courier


@allure.epic("Яндекс.Самокат API")
@allure.feature("Создание курьера")
class TestCourierCreate:

    @allure.story("Позитивный сценарий: курьера можно создать")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Курьера можно создать — успешный запрос возвращает 201 и ok: true")
    @allure.description(
        "Проверяем, что при передаче всех обязательных полей курьер создаётся."
    )
    def test_create_courier_success(self):
        with allure.step("Подготовить тело запроса с валидными login, password, firstName"):
            payload = {
                "login": generate_random_string(10),
                "password": generate_random_string(10),
                "firstName": generate_random_string(10),
            }
            allure.attach(str(payload), name="payload")

        try:
            with allure.step("Отправить POST /api/v1/courier"):
                response = requests.post(CREATE_COURIER_URL, json=payload)
                allure.attach(str(response.status_code), name="status_code")
                allure.attach(response.text, name="response_body")

            with allure.step("Проверить, что код ответа = 201"):
                assert (
                    response.status_code == 201
                ), f"Ожидался код 201, получен {response.status_code}"

            with allure.step('Проверить, что тело ответа содержит {"ok": true}'):
                assert response.json().get("ok") is True, 'Ожидался ответ {"ok": true}'
        finally:
            # Teardown — удаляем созданного курьера, если он успел создаться
            with allure.step("Teardown: удалить созданного курьера"):
                courier_id = login_courier(payload["login"], payload["password"])
                if courier_id is not None:
                    delete_courier(courier_id)

    @allure.story("Негативный сценарий: дубликат логина")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Повторная регистрация с тем же логином возвращает 409.")
    def test_create_courier_duplicate_login(
        self, create_courier_and_return_login_password
    ):
        with allure.step("Подготовить payload с существующими login/password/firstName"):
            login, password, first_name = create_courier_and_return_login_password
            payload = {
                "login": login,
                "password": password,
                "firstName": first_name,
            }
            allure.attach(str(payload), name="payload (дубликат)")

        with allure.step("Отправить повторный POST /api/v1/courier"):
            response = requests.post(CREATE_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 409"):
            assert (
                response.status_code == 409
            ), f"Ожидался код 409, получен {response.status_code}"

        with allure.step("Проверить текст сообщения об ошибке"):
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.story("Негативный сценарий: отсутствует обязательное поле")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Если нет поля login, запрос возвращает ошибку 400")
    @allure.description("Без обязательного поля login возвращается 400.")
    def test_create_courier_without_login(self):
        with allure.step("Подготовить payload без поля login"):
            payload = {
                "password": generate_random_string(10),
                "firstName": generate_random_string(10),
            }
            allure.attach(str(payload), name="payload (без login)")

        with allure.step("Отправить POST /api/v1/courier"):
            response = requests.post(CREATE_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 400"):
            assert (
                response.status_code == 400
            ), f"Ожидался код 400, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert "Недостаточно данных для создания учетной записи" in response.json().get(
                "message", ""
            )

    @allure.story("Негативный сценарий: отсутствует обязательное поле")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Если нет поля password, запрос возвращает ошибку 400")
    @allure.description("Без обязательного поля password возвращается 400.")
    def test_create_courier_without_password(self):
        with allure.step("Подготовить payload без поля password"):
            payload = {
                "login": generate_random_string(10),
                "firstName": generate_random_string(10),
            }
            allure.attach(str(payload), name="payload (без password)")

        with allure.step("Отправить POST /api/v1/courier"):
            response = requests.post(CREATE_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 400"):
            assert (
                response.status_code == 400
            ), f"Ожидался код 400, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert "Недостаточно данных для создания учетной записи" in response.json().get(
                "message", ""
            )

    @allure.story("Негативный сценарий: отсутствует обязательное поле (баг API)")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Если нет поля firstName, ожидаем 400 (известный баг: фактически 201)")
    @allure.description(
        "По документации firstName — обязательное поле и запрос без него "
        "должен возвращать 400. Фактически API возвращает 201 и создаёт курьера. "
        "Тест помечен xfail, чтобы зафиксировать расхождение документации и реального API."
    )
    @pytest.mark.xfail(
        reason="Известный баг API: документация требует firstName, но API принимает запрос без него и возвращает 201",
        strict=False,
    )
    def test_create_courier_without_first_name(self):
        with allure.step("Подготовить payload без поля firstName"):
            payload = {
                "login": generate_random_string(10),
                "password": generate_random_string(10),
            }
            allure.attach(str(payload), name="payload (без firstName)")

        try:
            with allure.step("Отправить POST /api/v1/courier"):
                response = requests.post(CREATE_COURIER_URL, json=payload)
                allure.attach(str(response.status_code), name="status_code")
                allure.attach(response.text, name="response_body")

            with allure.step("Проверить, что код ответа = 400 (по документации)"):
                assert (
                    response.status_code == 400
                ), f"Ожидался код 400 по документации, получен {response.status_code}"

            with allure.step("Проверить сообщение об ошибке"):
                assert "Недостаточно данных для создания учетной записи" in response.json().get(
                    "message", ""
                )
        finally:
            # Страховка: если API создал курьера (как и происходит сейчас) — удалим его
            with allure.step("Teardown: удалить курьера, если он был создан"):
                courier_id = login_courier(payload["login"], payload["password"])
                if courier_id is not None:
                    delete_courier(courier_id)


    @allure.story("Негативный сценарий: уже существующий логин")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title(
        "Если создать пользователя с логином, который уже есть, возвращается ошибка"
    )
    @allure.description(
        "Попытка создания курьера с уже существующим логином (но другим паролем/именем) возвращает 409."
    )
    def test_create_courier_with_existing_login_different_data(
        self, create_courier_and_return_login_password
    ):
        with allure.step("Подготовить payload с тем же login, но другим password/firstName"):
            login, _, _ = create_courier_and_return_login_password
            payload = {
                "login": login,
                "password": generate_random_string(10),
                "firstName": generate_random_string(10),
            }
            allure.attach(str(payload), name="payload (дубликат login)")

        with allure.step("Отправить POST /api/v1/courier"):
            response = requests.post(CREATE_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 409"):
            assert (
                response.status_code == 409
            ), f"Ожидался код 409, получен {response.status_code}"

        with allure.step("Проверить, что в ответе есть поле 'message'"):
            assert "message" in response.json()
