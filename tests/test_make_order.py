import allure
import requests
import pytest
from generators.urls import Urls

class TestMakeOrder:
    @allure.title('Проверка создания заказа')
    @allure.description('Создание POST-запроса для создания заказа')
    @pytest.mark.parametrize("color", [
    ["BLACK"],
    ["GREY"], 
    ["BLACK", "GREY"],
    []
])
    def test_create_order_with_different_colors(self, color):
        order_data = {
            "firstName": "Naruto",
            "lastName": "Uchiha", 
            "address": "Konoha, 1242 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2025-11-11", 
            "comment": "Saske, come back to Konoha",
            "color": color
        }
        response = requests.post(Urls.create_order, json=order_data)
        assert response.status_code == 201
        assert 'track' in response.json()
    
        track = response.json()["track"]
        requests.put(Urls.delete_order, json={"track": track})



