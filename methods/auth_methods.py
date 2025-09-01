import allure
import requests

from urls import BASE_URL, AUTH_URL


class AuthMethods:
    @allure.step("Инициализировать клиент авторизации")
    def __init__(self):
        self.url = BASE_URL + AUTH_URL

    @allure.step("Авторизоваться с переданными учётными данными")
    def login(self, credentials: dict):
        resp = requests.post(url=self.url, data=credentials)
        return resp.status_code, resp.json()

    @allure.step("Получить Bearer-токен для пользователя")
    def get_bearer_token(self, credentials: dict) -> str:
        resp = requests.post(url=self.url, data=credentials)
        token = resp.json()["token"]["access_token"]
        return f"Bearer {token}"
