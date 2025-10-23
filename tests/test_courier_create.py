import allure
import requests
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generators.urls import Urls
from generators.answers import Answers


class TestCourier:
    @allure.title('Проверка создания курьера')
    @allure.description('Создание POST-запроса для создания курьера')
    def test_coutier_create_success(self, courier_data):
        response = requests.post(Urls.courier_create,courier_data)
        assert response.status_code == 201 and response.json() == Answers.user_account_created_success
        login_response = requests.post(Urls.courier_login, json={
        "login": courier_data["login"],
        "password": courier_data["password"]
    })
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{Urls.courier_delete}/{courier_id}")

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
        if response.json() != Answers.request_the_same_login:
            allure.step("🚨 БАГ: Система возвращает некорректное сообщение об ошибке при дублировании логина")
        assert response.json() == Answers.request_the_same_login, "Ожидалась ошибка дублирования логина"

    @allure.title('Проверка невозможности создания курьера без одного из обязательных полей(логин, пароль)')
    @allure.description('Создание POST-запроса для создания курьера с неполными данными')
    def test_coutier_create_empty_params_failed(self, invalid_courier_data):
        response = requests.post(Urls.courier_create, invalid_courier_data)
        assert response.json() == Answers.reqest_without_login

    @allure.title('Проверка появления ошибки при создании курьера без имени')
    @allure.issue('BUG-2', 'Система не возвращает корректную ошибку при создании курьера без имени')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_courier_create_empty_name_failed(self, courier_without_name):
        with allure.step("Отправляем запрос на создание курьера без имени"):
            response = requests.post(Urls.courier_create, courier_without_name)
    
        with allure.step("Проверяем, что возвращается корректная ошибка"):
            allure.attach(f"Ожидаемый ответ: {Answers.reqest_without_login}", name="Expected")
            allure.attach(f"Фактический ответ: {response.json()}", name="Actual")
            allure.attach(f"Статус код: {response.status_code}", name="Status Code")
        
        if response.json() != Answers.reqest_without_login:
            allure.step("БАГ: Система возвращает неверную ошибку")
            
        assert response.json() == Answers.reqest_without_login, "Ожидалась ошибка отсутствия логина"