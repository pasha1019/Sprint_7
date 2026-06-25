import pytest
import requests

from data.data import (
    CREATE_COURIER_ENDPOINT,
    LOGIN_COURIER_ENDPOINT,
    CREATE_ORDER_ENDPOINT,
    LIST_ORDERS_ENDPOINT,
    DELETE_COURIER_ENDPOINT,
    DEFAULT_ORDER_PAYLOAD,
)
from helpers.courier_helper import register_new_courier_and_return_login_password


@pytest.fixture
def courier_endpoint():
    return CREATE_COURIER_ENDPOINT


@pytest.fixture
def login_endpoint():
    return LOGIN_COURIER_ENDPOINT


@pytest.fixture
def order_endpoint():
    return CREATE_ORDER_ENDPOINT


@pytest.fixture
def list_orders_endpoint():
    return LIST_ORDERS_ENDPOINT


@pytest.fixture
def default_order_payload():
    return DEFAULT_ORDER_PAYLOAD.copy()


@pytest.fixture
def registered_courier():
    creds = register_new_courier_and_return_login_password()
    yield creds
    if creds:
        login = creds[0]
        password = creds[1]
        resp = requests.post(LOGIN_COURIER_ENDPOINT, data={
            "login": login,
            "password": password
        })
        if resp.status_code == 200:
            courier_id = resp.json().get("id")
            if courier_id:
                requests.delete(f"{DELETE_COURIER_ENDPOINT}/{courier_id}")


@pytest.fixture
def registered_courier_id():
    creds = register_new_courier_and_return_login_password()
    assert len(creds) == 3, "Курьер не создался"
    login, password, _ = creds
    resp = requests.post(LOGIN_COURIER_ENDPOINT, data={
        "login": login,
        "password": password
    })
    assert resp.status_code == 200
    courier_id = resp.json()["id"]
    yield courier_id
    requests.delete(f"{DELETE_COURIER_ENDPOINT}/{courier_id}")


@pytest.fixture
def created_order():
    response = requests.post(CREATE_ORDER_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD)
    assert response.status_code == 201
    track = response.json()["track"]
    yield track
