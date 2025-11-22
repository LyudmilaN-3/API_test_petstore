import pytest

from sources.user_support import (
    delete_user,
    get_data_for_create_user,
    register_new_user as register,
)
from sources.pet_support import (
    delete_pet,
    get_data_for_post_pet,
    register_new_pet
)


@pytest.fixture
def get_new_user_data():
    payload = get_data_for_create_user()
    return payload


@pytest.fixture
def get_new_pet_data():
    payload = get_data_for_post_pet()
    return payload


@pytest.fixture
def delete_fix_user():
    delete_user()


@pytest.fixture
def delete_fix_pet():
    delete_pet()


@pytest.fixture(name='new_user_data_response')
def get_response_with_new_user_data(get_new_user_data, request):
    new_user_data = get_new_user_data
    response = register(new_user_data)
    yield response, new_user_data
    delete_user(new_user_data)


@pytest.fixture(name='new_pet_data_response')
def get_response_with_new_pet_data(get_new_pet_data, request):
    new_pet_data = get_new_pet_data
    response = register_new_pet(new_pet_data)
    yield response, new_pet_data
    delete_pet(new_pet_data)
