import allure

from data import SUCCESSFUL_ORDER_DELETE_TEXT
from methods.listing_delete_methods import ListingDeleteMethods


class TestListingDelete:
    @allure.title("Удаление: автор объявления может удалить его")
    def test_delete_by_owner_200(self, token_and_listing_id):
        token, listing_id = token_and_listing_id
        status, body = ListingDeleteMethods(token, listing_id).delete()
        assert status == 200 and body["message"] == SUCCESSFUL_ORDER_DELETE_TEXT
