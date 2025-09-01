import allure

from data import AUTH_DATA_SECOND_USER, ERROR_EDIT_LISTING_WITHOUT_AUTH
from methods.auth_methods import AuthMethods
from methods.listing_update_methods import ListingUpdateMethods


class TestListingUpdate:
    @allure.title("Редактирование: автор объявления может редактировать")
    def test_update_by_owner_200(self, token_and_listing_id, new_email):
        token, listing_id = token_and_listing_id
        status, body = ListingUpdateMethods(token, listing_id, new_name=new_email).patch()
        assert status == 200 and body["name"] == new_email

    @allure.title("Редактирование: чужой пользователь не может редактировать (401)")
    def test_update_by_other_user_401(self, token_and_listing_id, new_email):
        _, listing_id = token_and_listing_id
        foreign_token = AuthMethods().get_bearer_token(AUTH_DATA_SECOND_USER)
        status, body = ListingUpdateMethods(foreign_token, listing_id, new_name=new_email).patch()
        assert status == 401 and body["message"] == ERROR_EDIT_LISTING_WITHOUT_AUTH
