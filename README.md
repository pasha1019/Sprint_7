# Sprint_7

API-тесты для сервиса [qa-scooter.education-services.ru](https://qa-scooter.education-services.ru)

## Структура проекта

```
.
├── conftest.py              # Общие фикстуры (registered_courier, created_order и др.)
├── data/
│   ├── data.py              # Эндпоинты, сообщения об ошибках, хелпер get_courier_id()
├── helpers/
│   └── courier_helper.py    # Генерация случайных данных и регистрация курьера
├── tests/
│   └── API/
│       ├── test_accept_order.py        # Принятие заказа курьером
│       ├── test_create_courier.py      # Создание курьера
│       ├── test_create_order.py        # Создание заказа (параметризация по цветам)
│       ├── test_delete_courier.py      # Удаление курьера
│       ├── test_get_order_by_track.py  # Получение заказа по треку
│       ├── test_list_orders.py         # Получение списка заказов
│       └── test_login_courier.py       # Авторизация курьера
├── pyproject.toml           # Конфигурация проекта и pytest
├── requirements.txt         # Зависимости
└── Practicum.postman_collection.json
```

## Установка

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest
```

С отчётом Allure:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Эндпоинты

| Метод | Эндпоинт | Описание |
|-------|----------|----------|
| POST | `/api/v1/courier` | Создание курьера |
| POST | `/api/v1/courier/login` | Авторизация курьера |
| DELETE | `/api/v1/courier/{id}` | Удаление курьера |
| POST | `/api/v1/orders` | Создание заказа |
| GET | `/api/v1/orders` | Список заказов |
| PUT | `/api/v1/orders/accept/{id}` | Принятие заказа курьером |
| GET | `/api/v1/orders/track` | Получение заказа по треку |

## Известные проблемы

- `test_login_missing_password` — помечен `xfail`. Сервер зависает (ReadTimeout), если в теле `POST /api/v1/courier/login` отсутствует ключ `password`. Баг на стороне API.
