import requests
import allure

from data.data import ORDERS_ENDPOINT, REQUEST_TIMEOUT


class TestListOrders:

    @allure.title("Список заказов возвращается")
    @allure.description("Проверяем, что тело ответа содержит поле orders — список")
    def test_list_orders_returns_list(self):
        response = requests.get(ORDERS_ENDPOINT, params={"limit": 10}, timeout=REQUEST_TIMEOUT)
        assert response.status_code == 200
        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
