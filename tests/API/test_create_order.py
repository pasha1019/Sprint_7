import pytest
import requests
import allure

from data.data import ORDERS_ENDPOINT, DEFAULT_ORDER_PAYLOAD, REQUEST_TIMEOUT


class TestCreateOrder:

    @allure.title("Создание заказа с разными комбинациями цветов")
    @allure.description("Параметризованный тест: BLACK, GREY, оба цвета, без цвета")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        [],
        None,
    ])
    def test_create_order_with_colors(self, colors):
        payload = DEFAULT_ORDER_PAYLOAD.copy()
        if colors is not None:
            payload["color"] = colors

        response = requests.post(ORDERS_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 201
        body = response.json()
        assert "track" in body
        assert isinstance(body["track"], int)
