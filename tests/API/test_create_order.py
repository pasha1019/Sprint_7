import pytest
import requests
import allure

from data.data import CREATE_ORDER_ENDPOINT, DEFAULT_ORDER_PAYLOAD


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

        response = requests.post(CREATE_ORDER_ENDPOINT, json=payload)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
