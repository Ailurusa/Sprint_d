import requests
import allure
from urls import BASE_URL, REGISTER_URL


class RegistrationMethods:
    @allure.step("Инициализировать клиент регистрации")
    def __init__(self):
        self.url = BASE_URL + REGISTER_URL

    @allure.step("Зарегистрировать пользователя с email: {email}")
    def register(self, email: str):
        payload = {
            "email": email,
            "password": email,
            "submitPassword": email
        }
        resp = requests.post(url=self.url, data=payload)
        return resp.status_code, resp.json()
