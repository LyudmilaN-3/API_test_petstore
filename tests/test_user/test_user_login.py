import allure
import requests

from http import HTTPStatus

from sources import urls, data
from sources.constants import Constants


class TestUserLogin:

    @allure.title('Проверка возможности логина пользователя')
    def test_login_exist_user_available_success(self, new_user_data_response):
        username = new_user_data_response[1]['username']
        password = new_user_data_response[1]['password']
        url = f'{urls.POST_REG_USER_ROUTE}/login/?username={username}&password={password}'
        response = requests.get(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.OK
        assert Constants.MESSAGE_FOR_LOGIN_USER in response.json()['message']

    @allure.title('Проверка невозможности логина пользователя с неправильным username')
    def test_login_exist_user_with_wrong_username_unavailable_success(self, new_user_data_response):
        username = new_user_data_response[1]['username']
        password = new_user_data_response[1]['password']
        url = f'{urls.POST_REG_USER_ROUTE}/login/?username=new{username}&password={password}'
        response = requests.get(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.BAD_REQUEST
