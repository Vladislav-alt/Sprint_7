import allure
import pytest
import requests
from data import Orders
from handle import Handle
from urls import Urls


class TestCreateOrder:

    @pytest.mark.parametrize(
        "color_data",
        [
            {"color": ["BLACK"]},
            {"color": ["GREY"]},
            {"color": []},
            {"color": ["BLACK", "GREY"]},
        ],
    )
    @allure.title("Создание заказа с разными цветами: {color_data}")
    def test_create_order_with_different_colors(self, color_data):
        order_data = Orders.data_order.copy()
        order_data.update(color_data)

        response = requests.post(f"{Urls.URL}{Handle.CREATE_ORDER}", json=order_data)

        assert response.status_code == 201
        assert "track" in response.json()

        track = response.json()["track"]
        assert isinstance(track, int)
        assert track > 0
