import allure

from data import ERROR_REGISTER_NOT_UNIQUE_EMAIL
from methods.registration_methods import RegistrationMethods


class TestRegistration:
    @allure.title("Регистрация: успешная регистрация нового пользователя (уникальный email)")
    def test_register_unique_email_201(self, new_email):
        status, body = RegistrationMethods().register(new_email)
        assert status == 201 and body["user"]["email"] == new_email

    @allure.title("Регистрация: повторная регистрация — ожидаем 400 и текст ошибки")
    def test_register_duplicate_email_400(self, new_email):
        client = RegistrationMethods()
        client.register(new_email)
        status, body = client.register(new_email)
        assert status == 400 and body["message"] == ERROR_REGISTER_NOT_UNIQUE_EMAIL
