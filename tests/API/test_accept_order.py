import requests
import allure

from data.data import (
    ACCEPT_ORDER_ENDPOINT,
    CREATE_ORDER_ENDPOINT,
    DEFAULT_ORDER_PAYLOAD,
    ERROR_400_NOT_ENOUGH_DATA_SEARCH,
    ERROR_404_COURIER_NOT_FOUND_ACCEPT,
    ERROR_404_ORDER_ID_NOT_FOUND,
    ERROR_404_NOT_FOUND,
)


class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером возвращает ok true")
    def test_accept_order_success(self, registered_courier_id):
        courier_id = registered_courier_id
        order_resp = requests.post(CREATE_ORDER_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD)
        assert order_resp.status_code == 201
        track = order_resp.json()["track"]
        order_by_track = requests.get(
            f"https://qa-scooter.education-services.ru/api/v1/orders/track",
            params={"t": track}
        )
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{order_id}",
            params={"courierId": courier_id}
        )
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Запрос без id курьера возвращает ошибку")
    def test_accept_order_no_courier_id(self):
        order_resp = requests.post(CREATE_ORDER_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD)
        assert order_resp.status_code == 201
        track = order_resp.json()["track"]
        order_by_track = requests.get(
            f"https://qa-scooter.education-services.ru/api/v1/orders/track",
            params={"t": track}
        )
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(f"{ACCEPT_ORDER_ENDPOINT}/{order_id}")
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Запрос с неверным id курьера возвращает ошибку")
    def test_accept_order_invalid_courier_id(self):
        order_resp = requests.post(CREATE_ORDER_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD)
        assert order_resp.status_code == 201
        track = order_resp.json()["track"]
        order_by_track = requests.get(
            f"https://qa-scooter.education-services.ru/api/v1/orders/track",
            params={"t": track}
        )
        order_id = order_by_track.json()["order"]["id"]

        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/{order_id}",
            params={"courierId": 0}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_COURIER_NOT_FOUND_ACCEPT

    @allure.title("Запрос без id заказа возвращает ошибку")
    def test_accept_order_no_order_id(self, registered_courier_id):
        courier_id = registered_courier_id
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/",
            params={"courierId": courier_id}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_NOT_FOUND

    @allure.title("Запрос с неверным id заказа возвращает ошибку")
    def test_accept_order_invalid_order_id(self, registered_courier_id):
        courier_id = registered_courier_id
        response = requests.put(
            f"{ACCEPT_ORDER_ENDPOINT}/999999999",
            params={"courierId": courier_id}
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ORDER_ID_NOT_FOUND
