import pytest
import requests
import allure

from data.data import (
    LOGIN_COURIER_ENDPOINT,
    ERROR_404_ACCOUNT_NOT_FOUND,
    ERROR_400_NOT_ENOUGH_DATA_LOGIN,
    REQUEST_TIMEOUT,
)
from helpers.courier_helper import generate_random_string


class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    @allure.description("Проверяем, что при корректных логине и пароле возвращается id")
    def test_login_courier_success(self, registered_courier):
        login, password, _ = registered_courier
        response = requests.post(
            LOGIN_COURIER_ENDPOINT,
            data={"login": login, "password": password},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Ошибка при неверном пароле")
    def test_login_courier_wrong_password(self, registered_courier):
        login, password, _ = registered_courier
        payload = {"login": login, "password": generate_random_string(10)}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при неверном логине")
    def test_login_courier_wrong_login(self, registered_courier):
        _, password, _ = registered_courier
        payload = {"login": generate_random_string(10), "password": password}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при авторизации несуществующего пользователя")
    def test_login_nonexistent_courier(self):
        payload = {"login": generate_random_string(10), "password": generate_random_string(10)}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при отсутствии пароля")
    @pytest.mark.xfail(
        strict=False,
        reason=(
            "Сервер зависает (ReadTimeout), если в теле запроса отсутствует ключ 'password'. "
            "POST /api/v1/courier/login c {'login': '...'} не возвращает ответ — соединение "
            "обрывается по таймауту. При этом POST /api/v1/courier (создание курьера) "
            "корректно отдаёт 400 при отсутствии password. Баг на стороне API."
        ),
    )
    def test_login_missing_password(self):
        payload = {"login": generate_random_string(10)}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=10)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_LOGIN

    @allure.title("Ошибка при отсутствии логина")
    def test_login_missing_login(self):
        payload = {"password": generate_random_string(10)}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_LOGIN
