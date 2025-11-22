import allure
import requests

from http import HTTPStatus

from sources import data, urls


class TestUserGet:

    @allure.title('Проверка возможности получения зарегистрированного пользователя')
    def test_get_exist_user_available_success(self, new_user_data_response):
        post_id = new_user_data_response[0].json()['message']
        username = new_user_data_response[1]['username']
        url = f'{urls.POST_REG_USER_ROUTE}/{username}'
        response = requests.get(url=url, headers=data.headers)
        get_id = response.json()['id']
        assert response.status_code == HTTPStatus.OK
        assert get_id == int(post_id)

    @allure.title('Проверка невозможности получения незарегистрированного пользователя')
    def test_get_not_exist_user_unavailable_success(self, new_user_data_response):
        username = new_user_data_response[1]['username']
        url = f'{urls.POST_REG_USER_ROUTE}/{username}new'
        response = requests.get(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.NOT_FOUND
