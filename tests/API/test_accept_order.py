import requests
import allure

from data.data import (
    ACCEPT_ORDER_ENDPOINT,
    GET_ORDER_BY_TRACK_ENDPOINT,
    ERROR_400_NOT_ENOUGH_DATA_SEARCH,
    ERROR_404_COURIER_NOT_FOUND_ACCEPT,
    ERROR_404_ORDER_ID_NOT_FOUND,
    ERROR_404_NOT_FOUND,
)
from data.data import get_courier_id


class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером возвращает ok true")
    def test_accept_order_success(self, created_order, registered_courier):
        track = created_order
        creds = registered_courier
        login, password, _ = creds
        courier_id = get_courier_id(login, password)
        assert courier_id is not None

        order_by_track = requests.get(
            GET_ORDER_BY_TRACK_ENDPOINT, params={"t": track}
        )
        assert order_by_track.status_code == 200
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{order_id}",
            params={"courierId": courier_id}
        )
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Запрос без id курьера возвращает ошибку")
    def test_accept_order_no_courier_id(self, created_order):
        track = created_order
        order_by_track = requests.get(
            GET_ORDER_BY_TRACK_ENDPOINT, params={"t": track}
        )
        assert order_by_track.status_code == 200
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(f"{ACCEPT_ORDER_ENDPOINT}/{order_id}")
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Запрос с неверным id курьера возвращает ошибку")
    def test_accept_order_invalid_courier_id(self, created_order):
        track = created_order
        order_by_track = requests.get(
            GET_ORDER_BY_TRACK_ENDPOINT, params={"t": track}
        )
        assert order_by_track.status_code == 200
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{order_id}",
            params={"courierId": 0}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_COURIER_NOT_FOUND_ACCEPT

    @allure.title("Запрос без id заказа возвращает ошибку")
    def test_accept_order_no_order_id(self, registered_courier):
        creds = registered_courier
        login, password, _ = creds
        courier_id = get_courier_id(login, password)
        assert courier_id is not None

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/",
            params={"courierId": courier_id}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_NOT_FOUND

    @allure.title("Запрос с неверным id заказа возвращает ошибку")
    def test_accept_order_invalid_order_id(self, registered_courier):
        creds = registered_courier
        login, password, _ = creds
        courier_id = get_courier_id(login, password)
        assert courier_id is not None

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/999999999",
            params={"courierId": courier_id}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ORDER_ID_NOT_FOUND
