import random
import string

import requests
import allure

from data.data import (
    CREATE_COURIER_ENDPOINT,
    LOGIN_COURIER_ENDPOINT,
    ERROR_409_DUPLICATE_LOGIN,
    ERROR_400_NOT_ENOUGH_DATA_CREATE,
)


def _generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def _delete_courier(login, password):
    login_resp = requests.post(
        LOGIN_COURIER_ENDPOINT,
        data={"login": login, "password": password}
    )
    if login_resp.status_code == 200:
        courier_id = login_resp.json().get("id")
        if courier_id:
            requests.delete(f"{CREATE_COURIER_ENDPOINT}/{courier_id}")


class TestCreateCourier:

    @allure.title("Курьера можно создать")
    @allure.description("Проверяем, что запрос возвращает 201 и {'ok': true}")
    def test_create_courier_success(self):
        login = _generate_random_string(10)
        password = _generate_random_string(10)
        first_name = _generate_random_string(10)

        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        _delete_courier(login, password)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяем, что повторный запрос с тем же логином возвращает 409")
    def test_create_duplicate_courier_fails(self):
        login = _generate_random_string(10)
        password = _generate_random_string(10)
        first_name = _generate_random_string(10)

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response_first = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response_first.status_code == 201
        assert response_first.json() == {"ok": True}

        response_second = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response_second.status_code == 409
        assert response_second.json()["message"] == ERROR_409_DUPLICATE_LOGIN

        _delete_courier(login, password)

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
        login = _generate_random_string(10)
        password = _generate_random_string(10)

        payload = {"login": login, "password": password}
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        _delete_courier(login, password)
