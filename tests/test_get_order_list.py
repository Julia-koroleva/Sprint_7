import allure
import requests
import pytest
from generators.urls import Urls


class TestOrderList:
    @allure.title('Проверка возвращения списка заказов')
    @allure.description('GET-запрос для получения списка заказов')
    def test_get_order_list_success(self):
        response = requests.get(Urls.get_orderlist)
        assert response.status_code == 200
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)

   