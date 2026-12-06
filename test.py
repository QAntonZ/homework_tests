import pytest
from createfolderyandex import create_folder, take_list, delete_folder
from config import API_KEY, API_BASE_URL
from yandex_token import ya_token
from http.client import responses
import requests
import json

from first_lesons import check_age, check_triangle, fio


@pytest.fixture
def disk_prepare():
    create_folder(API_KEY, API_BASE_URL, ya_token, 'Folder')
    yield
    folders = take_list(API_BASE_URL, ya_token)
    for folder in folders:
        delete_folder(API_BASE_URL, folder, ya_token)


age_params = (
    (4, 'Доступ запрещён'),
    (17, 'Доступ запрещён'),
    (22, 'Доступ разрешён'),
    (18, 'Доступ разрешён')
)


@pytest.mark.parametrize(
    'x,expected',
    age_params
)
def test_age(x, expected):
    assert check_age(x) == expected


triangle_params = (
    (10, 10, 10, 'Равносторонний треугольник'),
    (10, 10, 14, 'Равнобедренный треугольник'),
    (10, 11, 12, 'Разносторонний треугольник'),
    (10, 20, 30, 'Треугольник не существует'),
    (0, 10, 10, 'Треугольник не существует'),
    (10, -10, -10, 'Треугольник не существует'),
    (10, 20, 20, 'Равнобедренный треугольник'),
    (20, 10, 20, 'Равнобедренный треугольник')
)


@pytest.mark.parametrize(
    'x, y, z, expected',
    triangle_params
)
def test_triangle(x, y, z, expected):
    assert check_triangle(x, y, z) == expected


fio_params = (
    (['Гагарин', 'Юрий', 'Алексеевич'], 'ГЮА'),
    (['Бисмарк', 'Отто', 'фон'], "БОф")
)


@pytest.mark.parametrize(
    'x,expected',
    fio_params
)
def test_fio(x, expected):
    assert fio(x) == expected


create_folder_params = (
    (API_KEY, API_BASE_URL, ya_token, "Folder 201", True, 201),
    (API_KEY, API_BASE_URL, ya_token, "Folder", True, 409),
    (API_KEY, API_BASE_URL, 234234, "Folder 409", False, 401)
)


@pytest.mark.parametrize(
    'key, url, token, folder_name, ans, expected',
    create_folder_params
)
def test_crate_folder(disk_prepare, key, url, token, folder_name, ans, expected):
    response = create_folder(key, url, token, folder_name)
    assert response.status_code == expected
    assert (folder_name in take_list(url, token)) is ans
