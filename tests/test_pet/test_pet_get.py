import allure
import requests

from http import HTTPStatus

from sources import data, urls


class TestPetGet:

    @allure.title('Проверка возможности получения зарегистрированного питомца')
    def test_get_exist_pet_available_success(self, new_pet_data_response):
        post_id_pet = new_pet_data_response[1]['id']
        url = f'{urls.POST_REG_PET_ROUTE}/{post_id_pet}'
        headers = data.headers
        response = requests.get(url=url, headers=headers)
        get_id = response.json()['id']
        assert response.status_code == HTTPStatus.OK
        assert get_id == int(post_id_pet)

    @allure.title('Проверка невозможности получения незарегистрированного питомца')
    def test_get_not_exist_pet_unavailable_success(self, new_pet_data_response):
        post_id_pet = new_pet_data_response[1]['id']
        url = f'{urls.POST_REG_PET_ROUTE}/123{post_id_pet}'
        headers = data.headers
        response = requests.get(url=url, headers=headers)
        assert response.status_code == HTTPStatus.NOT_FOUND
