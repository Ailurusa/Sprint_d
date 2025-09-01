import allure
import requests
from requests_toolbelt import MultipartEncoder

from urls import BASE_URL, CREATE_LISTING_URL


class ListingCreateMethods:
    @allure.step("Инициализировать клиент создания объявления")
    def __init__(self, auth_token: str, category: str):
        self.url = BASE_URL + CREATE_LISTING_URL
        self.headers = {"Authorization": auth_token}
        self.encoder = MultipartEncoder(fields={
            "name": "",
            "category": category,
            "condition": "Новый",
            "city": "Москва",
            "description": "",
            "price": "0",
        })
        self.headers["Content-Type"] = self.encoder.content_type

    @allure.step("Создать объявление")
    def create(self):
        resp = requests.post(url=self.url, headers=self.headers, data=self.encoder)
        return resp.status_code, resp.json()

    @allure.step("Создать объявление и вернуть его id")
    def create_and_get_id(self) -> int:
        _, body = self.create()
        return body["id"]
