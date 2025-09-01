import allure

from data import AUTH_DATA
from methods.auth_methods import AuthMethods


class TestAuth:
    @allure.title("Авторизация: успешный вход ранее зарегистрированного пользователя")
    def test_login_success_201(self):
        status, body = AuthMethods().login(AUTH_DATA)
        assert status == 201 and body["user"]["email"] == AUTH_DATA["email"]
