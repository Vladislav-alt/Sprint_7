import allure
import requests
from handle import Handle
from urls import Urls
from generator import (
    register_new_courier,
    register_new_courier_without_login,
    register_new_courier_without_password,
)


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        data = register_new_courier()
        response = requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=data)

        assert response.status_code == 201
        assert response.json().get("ok") == True

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self):
        data = register_new_courier()

        response1 = requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=data)
        assert response1.status_code == 201

        response2 = requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=data)
        assert response2.status_code == 409
        assert "Этот логин уже используется" in response2.text

    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login(self):
        data = register_new_courier_without_login()
        response = requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=data)
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text

    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):
        data = register_new_courier_without_password()
        response = requests.post(f"{Urls.URL}{Handle.CREATE_COURIER}", json=data)
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
