import requests

BASE_URL = "https://qa-scooter.education-services.ru"

CREATE_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
LOGIN_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier/login"
CREATE_ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders"
LIST_ORDERS_ENDPOINT = f"{BASE_URL}/api/v1/orders"

DELETE_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
ACCEPT_ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders/accept"
GET_ORDER_BY_TRACK_ENDPOINT = f"{BASE_URL}/api/v1/orders/track"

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
    resp = requests.post(LOGIN_COURIER_ENDPOINT, data={
        "login": login,
        "password": password
    })
    if resp.status_code == 200:
        return resp.json().get("id")
    return None
