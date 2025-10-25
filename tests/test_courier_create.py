import allure
import requests
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generators.urls import Urls
from conftest import cleanup_courier

from generators.answers import Answers


class TestCourier:
    @allure.title('Проверка создания курьера')
    @allure.description('Создание POST-запроса для создания курьера')
    def test_coutier_create_success(self, courier_data, cleanup_courier):
        response = requests.post(Urls.courier_create,courier_data)
        assert response.status_code == 201 and response.json() == Answers.user_account_created_success
        

    @allure.title('Проверка невозможности создания двух одинаковых курьеров')
    @allure.description('Создание POST-запроса для создания одинаковых курьеров')
    @allure.issue('BUG-001', 'Система не возвращает ошибку при создании дубликата курьера')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_equal_courier_create_failed(self, specific_courier):
        duplicate_data = {
            "login": specific_courier["login"],
            "password": "DifferentPassword123!",
            "firstName": "DifferentName"
        }
        response = requests.post(Urls.courier_create, duplicate_data)
        allure.attach(f"Ожидалось: {Answers.request_the_same_login}", name="Expected")
        allure.attach(f"Получено: {response.json()}", name="Actual")
        allure.attach(f"Статус код: {response.status_code}", name="Status Code")
    
        assert response.json() == Answers.request_the_same_login, "Ожидалась ошибка дублирования логина"

    @allure.title('Проверка невозможности создания курьера без одного из обязательных полей(логин/пароль, а также логин и пароль одновременно)')
    @allure.description('Создание POST-запроса для создания курьера с неполными данными')
    def test_coutier_create_empty_params_failed(self, invalid_courier_data):
        response = requests.post(Urls.courier_create, invalid_courier_data)
        assert response.json() == Answers.reqest_without_nessessary_datas
        
