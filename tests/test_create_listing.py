import allure
import pytest

from data import CATEGORIES
from methods.listing_create_methods import ListingCreateMethods


class TestListingCreate:
    @allure.title("Создание объявления: по всем категориям (параметризация)")
    @pytest.mark.parametrize("category", CATEGORIES)
    def test_create_listing_201(self, auth_token, category):
        status, body = ListingCreateMethods(auth_token, category).create()
        assert status == 201 and body["category"] == category
