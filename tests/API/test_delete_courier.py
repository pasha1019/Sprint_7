import requests
import allure

from data.data import (
    COURIER_ENDPOINT,
    ERROR_404_COURIER_NOT_FOUND,
    ERROR_404_NOT_FOUND,
    REQUEST_TIMEOUT,
)


class TestDeleteCourier:

    @allure.title("Успешное удаление курьера возвращает ok true")
    def test_delete_courier_success(self, registered_courier_id):
        response = requests.delete(
            f"{COURIER_ENDPOINT}/{registered_courier_id}",
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Запрос без id курьера возвращает ошибку")
    def test_delete_courier_no_id(self):
        response = requests.delete(f"{COURIER_ENDPOINT}/", timeout=REQUEST_TIMEOUT)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_NOT_FOUND

    @allure.title("Запрос с несуществующим id курьера возвращает ошибку")
    def test_delete_courier_nonexistent_id(self):
        response = requests.delete(f"{COURIER_ENDPOINT}/0", timeout=REQUEST_TIMEOUT)
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_COURIER_NOT_FOUND
