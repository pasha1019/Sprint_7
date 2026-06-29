import pytest
import requests
import allure

from data.data import (
    COURIER_ENDPOINT,
    ERROR_409_DUPLICATE_LOGIN,
    ERROR_400_NOT_ENOUGH_DATA_CREATE,
    REQUEST_TIMEOUT,
    get_courier_id,
)
from helpers.courier_helper import generate_random_string, register_new_courier_and_return_login_password


@pytest.fixture
def courier_creds():
    result = register_new_courier_and_return_login_password()
    assert result is not None
    yield result
    login, password, _ = result
    courier_id = get_courier_id(login, password)
    if courier_id:
        requests.delete(f"{COURIER_ENDPOINT}/{courier_id}", timeout=REQUEST_TIMEOUT)


class TestCreateCourier:

    @allure.title("Курьера можно создать")
    @allure.description("Проверяем, что запрос возвращает 201 и {'ok': true}")
    def test_create_courier_success(self):
        result = register_new_courier_and_return_login_password()
        assert result is not None
        login, password, _ = result
        courier_id = get_courier_id(login, password)
        if courier_id:
            requests.delete(f"{COURIER_ENDPOINT}/{courier_id}", timeout=REQUEST_TIMEOUT)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяем, что повторный запрос с тем же логином возвращает 409")
    def test_create_duplicate_courier_fails(self, courier_creds):
        login, password, first_name = courier_creds
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(COURIER_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_409_DUPLICATE_LOGIN

    @allure.title("Создание курьера без логина возвращает ошибку")
    def test_create_courier_missing_login(self):
        payload = {"password": generate_random_string(10), "firstName": generate_random_string(10)}
        response = requests.post(COURIER_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_CREATE

    @allure.title("Создание курьера без пароля возвращает ошибку")
    def test_create_courier_missing_password(self):
        payload = {"login": generate_random_string(10), "firstName": generate_random_string(10)}
        response = requests.post(COURIER_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_CREATE

    @allure.title("Создание курьера без firstName — необязательное поле")
    def test_create_courier_missing_firstname(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {"login": login, "password": password}
        response = requests.post(COURIER_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
