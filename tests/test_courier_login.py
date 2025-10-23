import allure
import requests
import pytest
from generators.urls import Urls
from generators.answers import Answers

class TestLogin:
    @allure.title('Проверка авторизации курьера')
    @allure.description('Создание POST-запроса для авторизации курьера')
    def test_login_courier_success(self, specific_courier):
        login_data = {
        "login": specific_courier["login"],
        "password": specific_courier["password"]
        }
        response = requests.post(Urls.courier_login, login_data)
        assert response.status_code == 200 and 'id' in response.json()
    
    @allure.title('Проверка появления ошибки при авторизации курьера с неверным паролем')
    @allure.description('Создание POST-запроса для авторизации курьера')
    def test_login_with_another_pass_failed(self, specific_courier, courier_data):
        login_data = {
        "login": specific_courier["login"],
        "password": courier_data["password"]
        }
        response = requests.post(Urls.courier_login, login_data)
        assert response.json() == Answers.login_with_another_log_pass
    
    @allure.title('Проверка появления ошибки при авторизации курьера с неверным логином')
    @allure.description('Создание POST-запроса для авторизации курьера')
    def test_login_with_another_log_failed(self, specific_courier, courier_data):
        login_data = {
        "login": courier_data["login"],
        "password": specific_courier["password"]
        }
        response = requests.post(Urls.courier_login, login_data)
        assert response.json() == Answers.login_with_another_log_pass


    @allure.title('Проверка появления ошибки при авторизации курьера с отсутствием одного из обязательных полей')
    @allure.description('Создание POST-запроса для авторизации курьера')
    def test_login_withot_nessessary_atributes_failed(self, invalid_courier_data):
        response=requests.post(Urls.courier_login, invalid_courier_data)
        assert response.json() == Answers.login_without_nessessary_atributes
