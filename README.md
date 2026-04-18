# Sprint_7 — Тестирование API учебного сервиса «Яндекс Самокат»

## Описание
Автотесты для API сервиса [Яндекс Самокат](https://qa-scooter.praktikum-services.ru/).
Документация API: [qa-scooter.praktikum-services.ru/docs/](https://qa-scooter.praktikum-services.ru/docs/)

## Содержание тестов

### Основное задание
1. **Создание курьера** (`tests/test_courier_create.py`)
   - Курьера можно создать — 201 и `{"ok": true}`
   - Нельзя создать двух одинаковых курьеров — 409
   - Если одного из обязательных полей нет — 400
   - Если создать с уже существующим логином — 409

2. **Логин курьера** (`tests/test_courier_login.py`)
   - Курьер может авторизоваться — 200 и `id`
   - Ошибка при неправильном логине или пароле — 404
   - Если какого-то поля нет — 400
   - Авторизация под несуществующим пользователем — 404

3. **Создание заказа** (`tests/test_order_create.py`)
   - Параметризация по цвету: `["BLACK"]`, `["GREY"]`, `["BLACK", "GREY"]`, `[]` (пустой массив)
   - Тело ответа содержит `track`

4. **Список заказов** (`tests/test_orders_list.py`)
   - В теле ответа возвращается список заказов

### Дополнительное задание
5. **Удаление курьера** (`tests/test_courier_delete.py`)
   - Успешное удаление — 200 и `{"ok": true}`
   - Без id — ошибка
   - С несуществующим id — ошибка

6. **Принятие заказа** (`tests/test_order_accept.py`)
   - Успешное принятие — 200 и `{"ok": true}`
   - Без courierId / orderId — ошибка
   - С неверными courierId / orderId — ошибка

7. **Получение заказа по номеру** (`tests/test_order_track.py`)
   - Успешный запрос — 200 и объект заказа
   - Без номера — ошибка
   - С несуществующим номером — ошибка

## Структура проекта
```
Sprint_7/
├── api/                        # Логические методы работы с API (централизованные)
│   ├── __init__.py
│   ├── courier_api.py          # create/login/delete курьера, формирование payload
│   └── order_api.py            # create/cancel/track заказа
├── data/
│   ├── __init__.py
│   ├── order_data.py           # Тестовые данные для заказов
│   └── messages.py             # Константы сообщений об ошибках API
├── tests/
│   ├── __init__.py
│   ├── test_courier_create.py
│   ├── test_courier_login.py
│   ├── test_courier_delete.py
│   ├── test_order_create.py
│   ├── test_order_accept.py
│   ├── test_order_track.py
│   └── test_orders_list.py
├── conftest.py                 # Фикстуры 
├── helpers.py                  # Технические утилиты (generate_random_string)
├── urls.py                     # URL-адреса API
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Технологии
- Python 3.10+
- pytest 7.4
- requests 2.31
- allure-pytest 2.13

## Запуск тестов

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Запустите тесты:
   ```bash
   pytest --alluredir=allure-results
   ```

3. Сгенерируйте Allure-отчёт:
   ```bash
   allure generate allure-results -o allure-report --clean
   ```

4. Откройте отчёт:
   ```bash
   allure open allure-report
   ```
