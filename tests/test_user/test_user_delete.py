import allure
import requests

from http import HTTPStatus

from sources import urls, data


class TestUserDelete:

    @allure.title('Проверка возможности удаления зарегистрированного пользователя')
    def test_delete_exist_user_available_success(self, new_user_data_response):
        username = new_user_data_response[1]['username']
        url = f'{urls.POST_REG_USER_ROUTE}/{username}'
        response = requests.delete(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.OK
        assert response.json()['message'] == username

    @allure.title('Проверка невозможности удаления незарегистрированного пользователя')
    def test_delete_not_exist_user_unavailable_success(self, new_user_data_response):
        username = new_user_data_response[1]['username']
        url = f'{urls.POST_REG_USER_ROUTE}/{username}new'
        response = requests.delete(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.NOT_FOUND
