import allure
import pytest

from http import HTTPStatus

from sources import data
from sources.pet_support import register_new_pet


class TestPetPost:

    @allure.title('Проверка возможности регистрации питомца')
    def test_post_pet_available_success(self, get_new_pet_data):
        id_pet = get_new_pet_data['id']
        response = register_new_pet(get_new_pet_data)
        assert response.status_code == HTTPStatus.OK
        assert response.json()['id'] == int(id_pet)

    @allure.title('Проверка невозможности регистрации питомца с невалидным id')
    @pytest.mark.parametrize('id', [*data.test_data_id])
    def test_post_pet_with_invalid_id_unavailable_success(self, id, get_new_pet_data):
        response = register_new_pet(get_new_pet_data)
        assert response.status_code == HTTPStatus.BAD_REQUEST
