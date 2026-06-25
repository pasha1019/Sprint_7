import pytest
import requests

from data.data import (
    CREATE_COURIER_ENDPOINT,
    DELETE_COURIER_ENDPOINT,
    CREATE_ORDER_ENDPOINT,
    DEFAULT_ORDER_PAYLOAD,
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
            requests.delete(f"{DELETE_COURIER_ENDPOINT}/{courier_id}")


@pytest.fixture
def registered_courier_id():
    creds = register_new_courier_and_return_login_password()
    assert len(creds) == 3, "Курьер не создался"
    login, password, _ = creds
    courier_id = get_courier_id(login, password)
    assert courier_id is not None, "Не удалось получить id курьера"
    yield courier_id
    requests.delete(f"{DELETE_COURIER_ENDPOINT}/{courier_id}")


@pytest.fixture
def created_order():
    response = requests.post(CREATE_ORDER_ENDPOINT, json=DEFAULT_ORDER_PAYLOAD)
    assert response.status_code == 201
    track = response.json()["track"]
    yield track
