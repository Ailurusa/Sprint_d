import allure
import requests
from requests_toolbelt import MultipartEncoder

from urls import BASE_URL, UPDATE_ORDER_URL


class ListingUpdateMethods:
    @allure.step("Инициализировать клиент изменения объявления")
    def __init__(self, auth_token: str, listing_id: int, new_name: str):
        self.url = BASE_URL + UPDATE_ORDER_URL + str(listing_id)
        self.headers = {"Authorization": auth_token}
        self.encoder = MultipartEncoder(fields={
            "price": "0",
            "name": new_name,
            "category": "Авто",
            "condition": "Новый",
            "city": "Москва",
            "description": "",
            "img1": None,
            "img2": None,
            "img3": None
        })
        self.headers["Content-Type"] = self.encoder.content_type

    @allure.step("Изменить объявление (PATCH)")
    def patch(self):
        resp = requests.patch(url=self.url, headers=self.headers, data=self.encoder)
        return resp.status_code, resp.json()
