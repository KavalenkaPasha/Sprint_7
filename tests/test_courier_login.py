"""
Тесты на логин курьера — POST /api/v1/courier/login.
"""

import allure

from api import login_courier
from data.messages import (
    COURIER_ACCOUNT_NOT_FOUND,
    COURIER_NOT_ENOUGH_DATA_LOGIN,
)
from helpers import generate_random_string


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

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 200"):
            assert response.status_code == 200, (
                f"Ожидался код 200, получен {response.status_code}"
            )

        with allure.step("Проверить, что в ответе есть поле 'id'"):
            body = response.json()
            assert "id" in body, 'Ответ не содержит поле "id"'

        with allure.step("Проверить, что 'id' является числом"):
            assert isinstance(body["id"], int), "id должен быть числом"

    @allure.story("Негативный сценарий: неверный пароль")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Ошибка при неправильном пароле")
    @allure.description(
        "При неверном пароле возвращается 404 и сообщение "
        f'"{COURIER_ACCOUNT_NOT_FOUND}".'
    )
    def test_login_courier_wrong_password(self, create_courier_and_return_login_password):
        with allure.step("Подготовить payload с валидным login и неверным password"):
            login, _, _ = create_courier_and_return_login_password
            payload = {"login": login, "password": "wrong_password_xyz"}

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_ACCOUNT_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_ACCOUNT_NOT_FOUND, (
                f'Ожидалось сообщение "{COURIER_ACCOUNT_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: неверный логин")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Ошибка при неправильном логине")
    @allure.description(
        "При неверном логине возвращается 404 и сообщение "
        f'"{COURIER_ACCOUNT_NOT_FOUND}".'
    )
    def test_login_courier_wrong_login(self, create_courier_and_return_login_password):
        with allure.step("Подготовить payload с неверным login и валидным password"):
            _, password, _ = create_courier_and_return_login_password
            payload = {"login": "wrong_login_xyz", "password": password}

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_ACCOUNT_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_ACCOUNT_NOT_FOUND, (
                f'Ожидалось сообщение "{COURIER_ACCOUNT_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: отсутствует обязательное поле")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Ошибка при отсутствии поля login")
    @allure.description(
        "Если не передать поле login, возвращается 400 и сообщение "
        f'"{COURIER_NOT_ENOUGH_DATA_LOGIN}".'
    )
    def test_login_courier_without_login(self):
        with allure.step("Подготовить payload без поля login"):
            payload = {"password": generate_random_string(10)}

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 400"):
            assert response.status_code == 400, (
                f"Ожидался код 400, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_NOT_ENOUGH_DATA_LOGIN}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_NOT_ENOUGH_DATA_LOGIN, (
                f'Ожидалось сообщение "{COURIER_NOT_ENOUGH_DATA_LOGIN}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: отсутствует обязательное поле (баг API)")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Ошибка при отсутствии поля password")
    @allure.description(
        "По документации должен возвращаться 400 и сообщение "
        f'"{COURIER_NOT_ENOUGH_DATA_LOGIN}". '
        "Известный баг API"
        "фактически может возвращаться 504 Gateway Timeout. "
        "Тест остаётся активным и будет падать, пока баг не исправят."
    )
    def test_login_courier_without_password(self):
        with allure.step("Подготовить payload без поля password"):
            payload = {"login": generate_random_string(10)}

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 400"):
            assert response.status_code == 400, (
                f"Ожидался код 400, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_NOT_ENOUGH_DATA_LOGIN}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_NOT_ENOUGH_DATA_LOGIN, (
                f'Ожидалось сообщение "{COURIER_NOT_ENOUGH_DATA_LOGIN}", '
                f'получено "{body.get("message")}"'
            )

    @allure.story("Негативный сценарий: несуществующий пользователь")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Авторизация под несуществующим пользователем возвращает ошибку")
    @allure.description(
        "Для несуществующего курьера возвращается 404 и сообщение "
        f'"{COURIER_ACCOUNT_NOT_FOUND}".'
    )
    def test_login_nonexistent_courier(self):
        with allure.step("Подготовить payload со случайными login и password"):
            payload = {
                "login": generate_random_string(15),
                "password": generate_random_string(15),
            }

        with allure.step("Отправить POST /api/v1/courier/login"):
            response = login_courier(payload)

        with allure.step("Проверить, что код ответа = 404"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )

        with allure.step(
            f'Проверить, что body["message"] == "{COURIER_ACCOUNT_NOT_FOUND}"'
        ):
            body = response.json()
            assert body.get("message") == COURIER_ACCOUNT_NOT_FOUND, (
                f'Ожидалось сообщение "{COURIER_ACCOUNT_NOT_FOUND}", '
                f'получено "{body.get("message")}"'
            )
