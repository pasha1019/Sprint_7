import requests
import allure

from data.data import (
    ACCEPT_ORDER_ENDPOINT,
    ERROR_400_NOT_ENOUGH_DATA_SEARCH,
    ERROR_404_COURIER_NOT_FOUND_ACCEPT,
    ERROR_404_ORDER_ID_NOT_FOUND,
    ERROR_404_NOT_FOUND,
    REQUEST_TIMEOUT,
)


class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером возвращает ok true")
    def test_accept_order_success(self, created_order_id, registered_courier_id):
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{created_order_id}",
            params={"courierId": registered_courier_id},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Запрос без id курьера возвращает ошибку")
    def test_accept_order_no_courier_id(self, created_order_id):
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{created_order_id}",
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Запрос с неверным id курьера возвращает ошибку")
    def test_accept_order_invalid_courier_id(self, created_order_id):
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{created_order_id}",
            params={"courierId": 0},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_COURIER_NOT_FOUND_ACCEPT

    @allure.title("Запрос без id заказа возвращает ошибку")
    def test_accept_order_no_order_id(self, registered_courier_id):
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/",
            params={"courierId": registered_courier_id},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_NOT_FOUND

    @allure.title("Запрос с неверным id заказа возвращает ошибку")
    def test_accept_order_invalid_order_id(self, registered_courier_id):
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/999999999",
            params={"courierId": registered_courier_id},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ORDER_ID_NOT_FOUND
