import os
import requests
import pytest

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

def create_folder(folder_name, token):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": folder_name}
    return requests.put(BASE_URL, headers=headers, params=params)

def folder_exists(folder_name, token):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": folder_name}
    response = requests.get(BASE_URL, headers=headers, params=params)
    return response.status_code == 200

def delete_folder(folder_name, token):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": folder_name}
    return requests.delete(BASE_URL, headers=headers, params=params)

@pytest.fixture
def yandex_token():
    token = os.environ.get("YANDEX_TOKEN")
    if not token:
        pytest.skip("Переменная окружения YANDEX_TOKEN не задана")
    return token

def test_create_folder_success(yandex_token):
    folder_name = "test_folder"
    if folder_exists(folder_name, yandex_token):
        delete_folder(folder_name, yandex_token)
    response = create_folder(folder_name, yandex_token)
    assert response.status_code == 201
    assert folder_exists(folder_name, yandex_token) is True
    delete_folder(folder_name, yandex_token)

def test_create_folder_already_exists(yandex_token):
    folder_name = "existing_folder"
    if not folder_exists(folder_name, yandex_token):
        create_folder(folder_name, yandex_token)
    response = create_folder(folder_name, yandex_token)
    assert response.status_code == 409
    delete_folder(folder_name, yandex_token)

def test_create_folder_invalid_token():
    fake_token = "invalid_token"
    folder_name = "test_folder"
    response = create_folder(folder_name, fake_token)
    assert response.status_code == 401