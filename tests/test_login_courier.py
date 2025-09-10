import allure
import requests
import pytest
from handle import Handle
from urls import Urls
from generator import register_new_courier
from data import Users


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_courier_login_success(self):

        courier_data = register_new_courier()
        requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=courier_data)

        login_data = {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }
        response = requests.post(f"{Urls.URL}{Handle.LOGIN_COURIER}", json=login_data)

        assert response.status_code == 200
        assert "id" in response.json()

        courier_id = response.json()["id"]
        requests.delete(f"{Urls.URL}{Handle.CREATE_COURIER}/{courier_id}")

    @allure.title("Ошибка авторизации с неверными данными")
    def test_courier_login_invalid_credentials(self):
        response = requests.post(
            f"{Urls.URL}{Handle.LOGIN_COURIER}", json=Users.data_negative
        )
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text

    @allure.title("Ошибка авторизации без логина")
    def test_courier_login_without_login(self):
        response = requests.post(
            f"{Urls.URL}{Handle.LOGIN_COURIER}", json=Users.data_without_login
        )
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text

    @allure.title("Ошибка авторизации без пароля")
    def test_courier_login_without_password(self):
        response = requests.post(
            f"{Urls.URL}{Handle.LOGIN_COURIER}", json=Users.data_without_password
        )
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text
