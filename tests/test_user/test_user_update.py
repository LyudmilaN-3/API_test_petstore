import allure
import requests
import pytest
import json

from http import HTTPStatus

from sources import data, urls
from sources.user_support import get_update_user_data


class TestUserPut:

    @allure.title('Проверка возможности изменения данных зарегистрированного пользователя')
    @pytest.mark.parametrize('update_field', ['firstName', 'lastName', 'email', 'password', 'phone'])
    def test_update_exist_user_available_success(self, update_field, new_user_data_response):
        post_id = new_user_data_response[0].json()['message']
        update_payload = new_user_data_response[1]
        update_field_value = new_user_data_response[1][update_field]
        update_field_new_value = get_update_user_data(update_field)
        update_payload['id'] = post_id
        update_payload[update_field] = update_field_new_value
        payload = json.dumps(update_payload)
        username = new_user_data_response[1]['username']
        url = f'{urls.POST_REG_USER_ROUTE}/{username}'
        headers = data.headers
        response = requests.put(url=url, data=payload, headers=headers)
        put_id = response.json()['message']
        assert response.status_code == HTTPStatus.OK
        assert post_id == put_id
        assert update_field_value != update_field_new_value

    @allure.title('Проверка возможности изменения username зарегистрированного пользователя')
    def test_update_username_exist_user_available_success(self, new_user_data_response):
        post_id = new_user_data_response[0].json()['message']
        update_payload = new_user_data_response[1]
        username_field_value = new_user_data_response[1]['username']
        username_field_new_value = get_update_user_data('username')
        update_payload['id'] = post_id
        update_payload['username'] = username_field_new_value
        payload = json.dumps(update_payload)
        url = f'{urls.POST_REG_USER_ROUTE}/{username_field_new_value}'
        response = requests.put(url=url, data=payload, headers=data.headers)
        put_id = response.json()['message']
        assert response.status_code == HTTPStatus.OK
        assert post_id == put_id
        assert username_field_value != username_field_new_value
