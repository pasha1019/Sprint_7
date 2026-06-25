import requests

BASE_URL = "https://qa-scooter.education-services.ru"
REQUEST_TIMEOUT = 15

COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
ORDERS_ENDPOINT = f"{BASE_URL}/api/v1/orders"
LOGIN_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier/login"
ACCEPT_ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders/accept"
GET_ORDER_BY_TRACK_ENDPOINT = f"{BASE_URL}/api/v1/orders/track"

CREATE_COURIER_ENDPOINT = COURIER_ENDPOINT
DELETE_COURIER_ENDPOINT = COURIER_ENDPOINT
CREATE_ORDER_ENDPOINT = ORDERS_ENDPOINT
LIST_ORDERS_ENDPOINT = ORDERS_ENDPOINT

ERROR_409_DUPLICATE_LOGIN = "Этот логин уже используется. Попробуйте другой."
ERROR_400_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
ERROR_400_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
ERROR_400_NOT_ENOUGH_DATA_SEARCH = "Недостаточно данных для поиска"
ERROR_404_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
ERROR_404_COURIER_NOT_FOUND = "Курьера с таким id нет."
ERROR_404_COURIER_NOT_FOUND_ACCEPT = "Курьера с таким id не существует"
ERROR_404_ORDER_NOT_FOUND = "Заказ не найден"
ERROR_404_ORDER_ID_NOT_FOUND = "Заказа с таким id не существует"
ERROR_404_NOT_FOUND = "Not Found."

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


def get_courier_id(login, password):
    try:
        resp = requests.post(LOGIN_COURIER_ENDPOINT, data={
            "login": login,
            "password": password
        }, timeout=REQUEST_TIMEOUT)
        if resp.status_code == 200:
            return resp.json().get("id")
    except requests.exceptions.RequestException:
        pass
    return None
