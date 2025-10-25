import pytest
import requests
import random
import string
from Sprint_7.generators.date import CreateUser
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generators.urls import Urls
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

@pytest.fixture
def specific_courier():
    """Фикстура создает курьера через API и удаляет после теста"""
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    user_data = {
        "login": f"test_courier_{random_suffix}",
        "password": "TestPassword123!",
        "firstName": "Ivan"  
    }
    create_response = requests.post(Urls.courier_create, json=user_data)
    assert create_response.status_code == 201, f"Не удалось создать курьера: {create_response.text}"
    login_response = requests.post(Urls.courier_login, json={
        "login": user_data["login"],
        "password": user_data["password"]
    })
    courier_id = login_response.json().get("id") if login_response.status_code == 200 else None
    yield user_data
    if courier_id:
        requests.delete(f"{Urls.courier_delete}/{courier_id}")

@pytest.fixture
def courier_data():
    courier = CreateUser.create_random_user()
    courier_data = courier.get_user_data()
    yield courier_data
   
@pytest.fixture(params=[
    {"login": "login", "password": "", "firstName": "firstName"},        # Пустой пароль
    {"login": "", "password": "valid_password123!", "firstName": "Ivan"}, # Пустой логин
    {"login": "", "password":"", "firstName":"Sasha"},
    ])
def invalid_courier_data(request):
    """Фикстура с невалидными данными для негативных тестов"""
    return request.param

@pytest.fixture(autouse=True)
def cleanup_courier(request):
    courier_id = None
    def teardown():
        if courier_id:
            print(f"Deleting courier with ID: {courier_id}")
            requests.delete(Urls.courier_delete, params={"id": courier_id})
    request.addfinalizer(teardown)
    return courier_id

@pytest.fixture
def courier_without_name():
    """Фикстура для курьера без имени с уникальным логином"""
    unique_login=f"courier_no_name_{random.randint(1000, 9999)}"
    return{
        "login": unique_login,
        "password": "password123!"
    }

@pytest.fixture
def delete_order_after_test():
    track_numbers = []  
    def _delete_order(track):
        track_numbers.append(track)
    yield _delete_order
    for track in track_numbers:
        print(f"Deleting order with track: {track}")
        response = requests.put(Urls.delete_order, json={"track": track})
        print(f"Delete response: {response.status_code} - {response.json()}")


