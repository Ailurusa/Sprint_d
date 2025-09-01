import allure
import pytest

from data import AUTH_DATA
from methods.auth_methods import AuthMethods
from methods.listing_create_methods import ListingCreateMethods
from utils.generator import unique_email


@allure.title("Сгенерировать уникальный email")
@pytest.fixture
def new_email() -> str:
    return unique_email()


@allure.title("Авторизоваться и вернуть Bearer-токен")
@pytest.fixture
def auth_token() -> str:
    return AuthMethods().get_bearer_token(AUTH_DATA)


@allure.title("Создать объявление и вернуть (token, listing_id)")
@pytest.fixture
def token_and_listing_id(auth_token):
    listing_id = ListingCreateMethods(auth_token, category="Авто").create_and_get_id()
    return auth_token, listing_id
