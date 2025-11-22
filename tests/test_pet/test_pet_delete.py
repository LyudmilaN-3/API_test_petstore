import allure
import requests

from http import HTTPStatus

from sources import urls, data


class TestPetDelete:

    @allure.title('Проверка возможности удаления зарегистрированного питомца')
    def test_delete_exist_pet_available_success(self, new_pet_data_response):
        id_pet = new_pet_data_response[1]['id']
        url = f'{urls.POST_REG_PET_ROUTE}/{id_pet}'
        response = requests.delete(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.OK
        assert response.json()['message'] == id_pet

    @allure.title('Проверка невозможности удаления незарегистрированного питомца')
    def test_delete_not_exist_pet_unavailable_success(self, new_pet_data_response):
        id_pet = new_pet_data_response[1]['id']
        url = f'{urls.POST_REG_PET_ROUTE}/{id_pet}new'
        response = requests.delete(url=url, headers=data.headers)
        assert response.status_code == HTTPStatus.NOT_FOUND
