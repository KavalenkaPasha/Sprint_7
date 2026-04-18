"""
Тексты сообщений об ошибках, возвращаемые API Яндекс Самоката.
Вынесены в отдельный модуль, чтобы при изменении текстов править в одном месте.
"""

# --- Курьер: создание ---
COURIER_LOGIN_ALREADY_USED = "Этот логин уже используется. Попробуйте другой."
COURIER_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"

# --- Курьер: логин ---
COURIER_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
COURIER_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"

# --- Курьер: удаление ---
COURIER_NOT_FOUND = "Not Found."
COURIER_ID_NOT_FOUND = "Курьера с таким id нет."

# --- Заказы ---
ORDER_NOT_FOUND_BY_TRACK = "Заказ не найден"
ORDER_NOT_ENOUGH_DATA_SEARCH = "Недостаточно данных для поиска"
ORDER_COURIER_ID_NOT_EXISTS = "Курьера с таким id не существует"
ORDER_ID_NOT_EXISTS = "Заказа с таким id не существует"
ORDER_NOT_ENOUGH_DATA = "недостаточно данных"  # подстрока для case-insensitive проверки
ORDER_ACCEPT_NOT_FOUND = "Not Found."
