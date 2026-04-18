"""
Тесты на логин курьера — POST /api/v1/courier/login.
"""

import allure
import requests
import pytest

from urls import LOGIN_COURIER_URL
from helpers import generate_random_string
from data.messages import (
    COURIER_ACCOUNT_NOT_FOUND,
    COURIER_NOT_ENOUGH_DATA_LOGIN,
)


@allure.epic("Яндекс.Самокат API")
@allure.feature("Логин курьера")
class TestCourierLogin:

    @allure.story("Позитивный сценарий: успешная авторизация")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Курьер может авторизоваться — успешный запрос возвращает id")
    @allure.description(
        "При правильных login и password возвращается 200 и id курьера."
    )
    def test_login_courier_success(self, create_courier_and_return_login_password):
        with allure.step("Подготовить payload с корректными login и password"):
            login, password, _ = create_courier_and_return_login_password
            payload = {"login": login, "password": password}
            allure.attach(str(payload), name="payload")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 200"):
            assert (
                response.status_code == 200
            ), f"Ожидался код 200, получен {response.status_code}"

        with allure.step("Проверить, что в ответе есть поле 'id'"):
            assert "id" in response.json(), 'Ответ не содержит поле "id"'

        with allure.step("Проверить, что 'id' является числом"):
            assert isinstance(response.json()["id"], int), "id должен быть числом"

    @allure.story("Негативный сценарий: неверный пароль")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Ошибка при неправильном пароле")
    @allure.description("При неверном пароле возвращается ошибка.")
    def test_login_courier_wrong_password(
        self, create_courier_and_return_login_password
    ):
        with allure.step("Подготовить payload с валидным login и неверным password"):
            login, _, _ = create_courier_and_return_login_password
            payload = {"login": login, "password": "wrong_password_xyz"}
            allure.attach(str(payload), name="payload (wrong password)")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert (
                response.status_code == 404
            ), f"Ожидался код 404, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json().get("message") == COURIER_ACCOUNT_NOT_FOUND

    @allure.story("Негативный сценарий: неверный логин")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Ошибка при неправильном логине")
    @allure.description("При неверном логине возвращается ошибка.")
    def test_login_courier_wrong_login(self, create_courier_and_return_login_password):
        with allure.step("Подготовить payload с неверным login и валидным password"):
            _, password, _ = create_courier_and_return_login_password
            payload = {"login": "wrong_login_xyz", "password": password}
            allure.attach(str(payload), name="payload (wrong login)")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert (
                response.status_code == 404
            ), f"Ожидался код 404, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json().get("message") == COURIER_ACCOUNT_NOT_FOUND

    @allure.story("Негативный сценарий: отсутствует обязательное поле")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Ошибка при отсутствии поля login")
    @allure.description("Если не передать поле login, возвращается 400.")
    def test_login_courier_without_login(self):
        with allure.step("Подготовить payload без поля login"):
            payload = {"password": generate_random_string(10)}
            allure.attach(str(payload), name="payload (без login)")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 400"):
            assert (
                response.status_code == 400
            ), f"Ожидался код 400, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.story("Негативный сценарий: отсутствует обязательное поле (известный баг API)")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Ошибка при отсутствии поля password")
    @allure.description(
        "По документации должен возвращаться 400. "
        "Известный баг API: фактически может возвращаться 504."
    )
    @pytest.mark.xfail(
        reason="Известный баг API: вместо 400 возвращается 504 Gateway Timeout",
        strict=False,
    )
    def test_login_courier_without_password(self):
        with allure.step("Подготовить payload без поля password"):
            payload = {"login": generate_random_string(10)}
            allure.attach(str(payload), name="payload (без password)")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 400"):
            assert response.status_code == 400

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json()["message"] == COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.story("Негативный сценарий: несуществующий пользователь")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Авторизация под несуществующим пользователем возвращает ошибку")
    @allure.description("Для несуществующего курьера возвращается 404.")
    def test_login_nonexistent_courier(self):
        with allure.step("Подготовить payload со случайными login и password"):
            payload = {
                "login": generate_random_string(15),
                "password": generate_random_string(15),
            }
            allure.attach(str(payload), name="payload (несуществующий курьер)")

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = requests.post(LOGIN_COURIER_URL, json=payload)
            allure.attach(str(response.status_code), name="status_code")
            allure.attach(response.text, name="response_body")

        with allure.step("Проверить, что код ответа = 404"):
            assert (
                response.status_code == 404
            ), f"Ожидался код 404, получен {response.status_code}"

        with allure.step("Проверить сообщение об ошибке"):
            assert response.json().get("message") == COURIER_ACCOUNT_NOT_FOUND
