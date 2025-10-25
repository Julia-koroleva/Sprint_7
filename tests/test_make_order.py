import allure
import requests
import pytest
from generators.urls import Urls
from generators.sets import TestData

class TestMakeOrder:
    
    @allure.title('Проверка создания заказа')
    @allure.description('Создание POST-запроса для создания заказа')
    @pytest.mark.parametrize("color", TestData.color_variants)
    def test_create_order_with_different_colors(self, color, delete_order_after_test):
        response = requests.post(Urls.create_order, json={**TestData.order_data, "color": color})
        assert response.status_code == 201
        assert 'track' in response.json()
        track = response.json()['track']
        delete_order_after_test(track)
