import allure
import json
import requests
import random
import string

from sources import data, urls
from sources.constants import Constants


@allure.step('Формирование тела запроса для регистрации пользователя')
def get_data_for_create_user():
    def generate_random_letter_string(length):
        letters = string.ascii_lowercase
        random_letter_string = ''.join(random.choice(letters) for _ in range(length))
        return random_letter_string

    def generate_random_number_string(length):
        numbers = string.digits
        random_number_string = ''.join(random.choice(numbers) for _ in range(length))
        random_number_string = random_number_string.lstrip('0')
        return random_number_string
    id = generate_random_number_string(Constants.ID_USER_LENGTH_VALID)
    username = generate_random_letter_string(Constants.USERNAME_LENGTH_VALID)
    firstname = generate_random_letter_string(Constants.FIRSTNAME_LENGTH_VALID)
    lastname = generate_random_letter_string(Constants.LASTNAME_LENGTH_VALID)
    email = f'{generate_random_letter_string(Constants.EMAIL_LENGTH_TO_AT_VALID)}@gmail.com'
    password = generate_random_letter_string(Constants.PASSWORD_LENGTH_VALID)
    phone = generate_random_number_string(Constants.PHONE_LENGTH_VALID)
    payload = {
        'id': id,
        'username': username,
        'firstName': firstname,
        'lastName': lastname,
        'email': email,
        'password': password,
        'phone': phone,
        'userStatus': 0
    }
    return payload


@allure.step('Регистрация нового пользователя')
def register_new_user(get_new_user_data):
    url = urls.POST_REG_USER_ROUTE
    payload = json.dumps(get_new_user_data)
    headers = data.headers
    return requests.post(url=url, data=payload, headers=headers)


@allure.step('Регистрация списка новых пользователей')
def register_new_users():
    url = urls.POST_REG_USERS_ROUTE
    user1 = get_data_for_create_user()
    user2 = get_data_for_create_user()
    payload = json.dumps([user1, user2])
    return requests.post(url=url, data=payload, headers=data.headers), (user1, user2)


@allure.step('Удаление пользователя')
def delete_user(get_new_user_data):
    username = get_new_user_data['username']
    url = f'{urls.POST_REG_USER_ROUTE}/{username}'
    requests.delete(url=url)


@allure.step('Формирование тела запроса с изменённым обязательным полем')
def get_update_user_data(update_field):
    if update_field == 'username':
        update_field = get_data_for_create_user()['username']
    if update_field == 'firstName':
        update_field = get_data_for_create_user()['firstName']
    if update_field == 'lastName':
        update_field = get_data_for_create_user()['lastName']
    if update_field == 'email':
        update_field = get_data_for_create_user()['email']
    if update_field == 'phone':
        update_field = get_data_for_create_user()['phone']
    return update_field
