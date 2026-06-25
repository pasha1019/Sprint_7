import pytest
import requests

from data.data import (
    COURIER_ENDPOINT,
    ORDERS_ENDPOINT,
    GET_ORDER_BY_TRACK_ENDPOINT,
    DEFAULT_ORDER_PAYLOAD,
    REQUEST_TIMEOUT,
    get_courier_id,
)
from helpers.courier_helper import register_new_courier_and_return_login_password


@pytest.fixture
def registered_courier():
    creds = register_new_courier_and_return_login_password()
    yield creds
    if creds:
        login, password, _ = creds
        courier_id = get_courier_id(login, password)
        if courier_id:
            requests.delete(f"{COURIER_ENDPOINT}/{courier_id}", timeout=REQUEST_TIMEOUT)


@pytest.fixture
def registered_courier_id():
    creds = register_new_courier_and_return_login_password()
    assert creds is not None, "Курьер не создался"
    login, password, _ = creds
    courier_id = get_courier_id(login, password)
    assert courier_id is not None, "Не удалось получить id курьера"
    yield courier_id
    if get_courier_id(login, password):
        requests.delete(f"{COURIER_ENDPOINT}/{courier_id}", timeout=REQUEST_TIMEOUT)


@pytest.fixture
def created_order():
    response = requests.post(ORDERS_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD, timeout=REQUEST_TIMEOUT)
    assert response.status_code == 201
    track = response.json()["track"]
    yield track


@pytest.fixture
def created_order_id(created_order):
    response = requests.get(
        GET_ORDER_BY_TRACK_ENDPOINT,
        params={"t": created_order},
        timeout=REQUEST_TIMEOUT,
    )
    assert response.status_code == 200
    return response.json()["order"]["id"]
