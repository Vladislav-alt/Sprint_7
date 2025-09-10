import pytest
import requests
from urls import Urls
from handle import Handle
from generator import register_new_courier


@pytest.fixture
def cleanup_courier():
    """
    Фикстура для создания и удаления курьера
    """
    courier_data = register_new_courier()
    yield courier_data

    login_data = {"login": courier_data["login"], "password": courier_data["password"]}

    try:
        login_response = requests.post(
            f"{Urls.URL}{Handle.LOGIN_COURIER}", json=login_data, timeout=3
        )
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(
                f"{Urls.URL}{Handle.CREATE_COURIER}/{courier_id}", timeout=3
            )
    except:
        pass
