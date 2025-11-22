import allure
import pytest

from http import HTTPStatus

from sources import data
from sources.constants import Constants
from sources.user_support import (
    delete_user,
    register_new_user,
    register_new_users
)


class TestUserPost:

    @allure.title('Проверка возможности создания пользователя')
    def test_create_user_available_success(self, new_user_data_response):
        assert new_user_data_response[0].status_code == HTTPStatus.OK

    @allure.title('Проверка возможности создания списка пользователей')
    def test_create_users_available_success(self):
        response = register_new_users()[0]
        delete_user(register_new_users()[1][0])
        delete_user(register_new_users()[1][1])
        assert response.status_code == HTTPStatus.OK
        assert response.json()['message'] == Constants.MESSAGE_SUCCESS

    @allure.title('Проверка невозможности создания пользователя с невалидным id')
    @pytest.mark.parametrize('id', [*data.test_data_id])
    def test_create_user_with_invalid_id_unavailable_success(self, get_new_user_data, id):
        get_new_user_data['id'] = id
        new_user_data = get_new_user_data
        response = register_new_user(new_user_data)
        delete_user(new_user_data)
        assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title('Проверка невозможности создания пользователя с невалидным firstname')
    @pytest.mark.parametrize('firstname', [*data.test_data_name])
    def test_create_user_with_invalid_firstname_unavailable_success(self, get_new_user_data, firstname):
        get_new_user_data['firstName'] = firstname
        new_user_data = get_new_user_data
        response = register_new_user(new_user_data)
        delete_user(new_user_data)
        assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title('Проверка невозможности создания пользователя с отсутствующим полем')
    @pytest.mark.parametrize('field', [*data.test_data_fields])
    def test_create_user_with_miss_field_unavailable_success(self, get_new_user_data, field):
        del get_new_user_data[field]
        new_user_data = get_new_user_data
        response = register_new_user(new_user_data)
        delete_user(new_user_data)
        assert response.status_code == HTTPStatus.BAD_REQUEST
