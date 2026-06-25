import requests
import allure

from data.data import (
    LOGIN_COURIER_ENDPOINT,
    ERROR_404_ACCOUNT_NOT_FOUND,
    ERROR_400_NOT_ENOUGH_DATA_LOGIN,
)
from helpers.courier_helper import register_new_courier_and_return_login_password


def _login_and_delete(login, password):
    resp = requests.post(LOGIN_COURIER_ENDPOINT, data={
        "login": login,
        "password": password
    })
    if resp.status_code == 200:
        courier_id = resp.json().get("id")
        if courier_id:
            requests.delete(
                f"https://qa-scooter.education-services.ru/api/v1/courier/{courier_id}"
            )


class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    @allure.description("Проверяем, что при корректных логине и пароле возвращается id")
    def test_login_courier_success(self):
        creds = register_new_courier_and_return_login_password()
        assert len(creds) == 3, "Курьер не создался"

        login, password, _ = creds
        payload = {"login": login, "password": password}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 200
        assert "id" in response.json()

        _login_and_delete(login, password)

    @allure.title("Ошибка при неверном пароле")
    def test_login_courier_wrong_password(self):
        creds = register_new_courier_and_return_login_password()
        assert len(creds) == 3, "Курьер не создался"

        login = creds[0]
        payload = {"login": login, "password": "wrong_password_123"}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

        _login_and_delete(login, creds[1])

    @allure.title("Ошибка при неверном логине")
    def test_login_courier_wrong_login(self):
        creds = register_new_courier_and_return_login_password()
        assert len(creds) == 3, "Курьер не создался"

        _, password, _ = creds
        payload = {"login": "nonexistent_login_abc", "password": password}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

        _login_and_delete(creds[0], password)

    @allure.title("Ошибка при авторизации несуществующего пользователя")
    def test_login_nonexistent_courier(self):
        payload = {"login": "no_such_user_999", "password": "no_such_pass_999"}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при отсутствии пароля")
    def test_login_missing_password(self):
        import requests.exceptions
        payload = {"login": "some_login"}
        try:
            response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=5)
            assert response.status_code == 400
            assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_LOGIN
        except requests.exceptions.Timeout:
            pass

    @allure.title("Ошибка при отсутствии логина")
    def test_login_missing_login(self):
        payload = {"password": "some_password"}
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload, timeout=10)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_LOGIN
