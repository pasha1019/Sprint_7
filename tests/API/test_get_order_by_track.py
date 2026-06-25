import allure
import requests

from data.data import (
    GET_ORDER_BY_TRACK_ENDPOINT,
    ERROR_400_NOT_ENOUGH_DATA_SEARCH,
    ERROR_404_ORDER_NOT_FOUND,
    REQUEST_TIMEOUT,
)


class TestGetOrderByTrack:

    @allure.title("Успешный запрос возвращает объект с заказом")
    def test_get_order_by_track_success(self, created_order):
        track = created_order

        response = requests.get(
            GET_ORDER_BY_TRACK_ENDPOINT,
            params={"t": track},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 200
        body = response.json()
        assert "order" in body
        assert body["order"]["track"] == track

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_by_track_no_track(self):
        response = requests.get(GET_ORDER_BY_TRACK_ENDPOINT, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_400_NOT_ENOUGH_DATA_SEARCH

    @allure.title("Запрос с несуществующим заказом возвращает ошибку")
    def test_get_order_by_track_nonexistent_track(self):
        response = requests.get(
            GET_ORDER_BY_TRACK_ENDPOINT,
            params={"t": 0},
            timeout=REQUEST_TIMEOUT,
        )
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_404_ORDER_NOT_FOUND
