class Users:
    data_negative = {
        "login": "non_existent_user_12345",
        "password": "invalid_password_12345"
    }
    
    data_without_login = {
        "login": "",
        "password": "some_password_123"
    }
    
    data_without_password = {
        "login": "test_user_123",
        "password": ""
    }


class Orders:
    data_order = {
        "firstName": "Ivan",
        "lastName": "Ivanov",
        "address": "Moscow, Red Square 1",
        "metroStation": 4,
        "phone": "+79991234567",
        "rentTime": 5,
        "deliveryDate": "2024-06-15",
        "comment": "Test order",
        "color": ["BLACK"]
    }