import allure
import requests
import random
import string
import json

from sources import urls, data
from sources.constants import Constants


@allure.step('Формирование тела запроса для регистрации питомца')
def get_data_for_post_pet():
    def generate_random_letter_string(length):
        letters = string.ascii_lowercase
        random_letter_string = ''.join(random.choice(letters) for i in range(length))
        return random_letter_string

    def generate_random_number_string(length):
        numbers = string.digits
        random_number_string = ''.join(random.choice(numbers) for i in range(length))
        random_number_string = random_number_string.lstrip('0')
        return random_number_string
    id = generate_random_number_string(Constants.ID_PET_LENGTH_VALID)
    category_name = generate_random_letter_string(Constants.CATEGORY_NAME_LENGTH_VALID)
    pet_name = generate_random_letter_string(Constants.PET_NAME_LENGTH_VALID)
    tag_name = generate_random_letter_string(Constants.TAG_NAME_LENGTH_VALID)
    payload = {
        "id": id,
        "category": {
            "id": 0,
            "name": category_name
        },
        "name": pet_name,
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
            "id": 0,
            "name": tag_name
            }
        ],
        "status": "available"
    }
    return payload


@allure.step('Регистрация нового питомца')
def register_new_pet(get_new_pet_data):
    url = urls.POST_REG_PET_ROUTE
    payload = json.dumps(get_new_pet_data)
    return requests.post(url=url, data=payload, headers=data.headers)


@allure.step('Удаление питомца')
def delete_pet(get_new_pet_data):
    id = get_new_pet_data['id']
    url = f'{urls.POST_REG_PET_ROUTE}/{id}'
    requests.delete(url=url)
