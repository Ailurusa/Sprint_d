import allure
import requests

from urls import BASE_URL, DELETE_ORDER_URL


class ListingDeleteMethods:
    @allure.step("Инициализировать клиент удаления объявления")
    def __init__(self, auth_token: str, listing_id: int):
        self.url = BASE_URL + DELETE_ORDER_URL + str(listing_id)
        self.headers = {"Authorization": auth_token}

    @allure.step("Удалить объявление (DELETE)")
    def delete(self):
        resp = requests.delete(url=self.url, headers=self.headers)
        return resp.status_code, resp.json()
