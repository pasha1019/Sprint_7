import requests
import allure

from data.data import (
    CREATE_COURIER_ENDPOINT,
    ERROR_409_DUPLICATE_LOGIN,
    ERROR_400_NOT_ENOUGH_DATA_CREATE,
)
from helpers.courier_helper import register_new_courier_and_return_login_password


class TestCreateCourier:

    @allure.title("Курьера можно создать")
    @allure.description("Проверяем, что запрос возвращает 201 и {'ok': true}")
    def test_create_courier_success(self):
        creds = register_new_courier_and_return_login_password()
        assert len(creds) == 3, f"Ожидался список из 3 элементов, получено: {len(creds)}"

    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяем, что повторный запрос с тем же логином возвращает 409")
    def test_create_duplicate_courier_fails(self):
        creds = register_new_courier_and_return_login_password()
        assert len(creds) == 3, "Первый курьер не создался"

        login, password, first_name = creds
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_409_DUPLICATE_LOGIN

    @allure.title("Создание курьера без логина возвращает ошибку")
    def test_create_courier_missing_login(self):
        payload = {"password": "somepass", "firstName": "somename"}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_CREATE

    @allure.title("Создание курьера без пароля возвращает ошибку")
    def test_create_courier_missing_password(self):
        payload = {"login": "samelogin123", "firstName": "somename"}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_CREATE

    @allure.title("Создание курьера без firstName — необязательное поле")
    def test_create_courier_missing_firstname(self):
        import string, random
        letters = string.ascii_lowercase
        login = ''.join(random.choice(letters) for _ in range(10))
        password = ''.join(random.choice(letters) for _ in range(10))
        payload = {"login": login, "password": password}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Успешный запрос возвращает ok true")
    def test_create_courier_returns_ok_true(self):
        import string, random
        letters = string.ascii_lowercase
        login = ''.join(random.choice(letters) for _ in range(10))
        password = ''.join(random.choice(letters) for _ in range(10))
        first_name = ''.join(random.choice(letters) for _ in range(10))
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
