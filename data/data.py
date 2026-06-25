BASE_URL = "https://qa-scooter.education-services.ru"

CREATE_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
LOGIN_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier/login"
CREATE_ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders"
LIST_ORDERS_ENDPOINT = f"{BASE_URL}/api/v1/orders"

ERROR_409_DUPLICATE_LOGIN = "Этот логин уже используется. Попробуйте другой."
ERROR_400_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
ERROR_400_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
ERROR_404_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"

DEFAULT_ORDER_PAYLOAD = {
    "firstName": "Автотест",
    "lastName": "Автотестов",
    "address": "г. Москва, ул. Тестовая, д. 1",
    "metroStation": "5",
    "phone": "+7 999 999 99 99",
    "rentTime": 2,
    "deliveryDate": "2026-07-01",
    "comment": "Автотест заказа"
}
