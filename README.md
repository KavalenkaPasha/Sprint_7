# Sprint 7 — API-тесты Яндекс.Самокат

Автоматизированные API-тесты для сервиса аренды самокатов
`https://qa-scooter.praktikum-services.ru`.
Документация API: `https://qa-scooter.praktikum-services.ru/docs/`.

## Стек
- Python 3.10+
- pytest 7.4
- requests 2.31
- allure-pytest 2.13

## Покрытие
Тесты покрывают все основные эндпоинты API:
- **Создание курьера** `POST /api/v1/courier`
- **Логин курьера** `POST /api/v1/courier/login`
- **Удаление курьера** `DELETE /api/v1/courier/{id}` *(доп. задание)*
- **Создание заказа** `POST /api/v1/orders`
- **Список заказов** `GET /api/v1/orders`
- **Принятие заказа** `PUT /api/v1/orders/accept/{id}` *(доп. задание)*
- **Получение заказа по треку** `GET /api/v1/orders/track` *(доп. задание)*

## Структура проекта

```
Sprint_7/
├── api.py              
├── conftest.py          
├── helpers.py             
├── urls.py                  
├── data/
│   ├── __init__.py
│   ├── order_data.py        
│   └── messages.py           
├── tests/
│   ├── __init__.py
│   ├── test_courier_create.py
│   ├── test_courier_login.py
│   ├── test_courier_delete.py
│   ├── test_order_create.py
│   ├── test_order_accept.py
│   ├── test_order_track.py
│   └── test_orders_list.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Как запускать

```bash
# 1. Установить зависимости
pip install -r requirements.txt

# 2. Запустить все тесты с генерацией Allure-результатов
pytest --alluredir=allure-results

# 3. Посмотреть отчёт (нужен установленный Allure CLI)
allure serve allure-results
```
