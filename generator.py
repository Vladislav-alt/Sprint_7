import random
import string
from faker import Faker

fake = Faker('ru_RU')

def generate_random_string(length=10):
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def register_new_courier():
    return {
        "login": f"courier_{generate_random_string(8)}",
        "password": generate_random_string(10),
        "firstName": fake.first_name()
    }

def register_new_courier_without_login():
    return {
        "password": generate_random_string(10),
        "firstName": fake.first_name()
    }

def register_new_courier_without_password():
    return {
        "login": f"courier_{generate_random_string(8)}",
        "firstName": fake.first_name()
    }