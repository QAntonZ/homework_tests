from http.client import responses
import requests
import json


def create_folder(key, url, ya_token, folder_name):
    params = {'path': folder_name}
    headers = {"Authorization": f"OAuth {ya_token}"}
    response = requests.put(f'{url}', params=params, headers=headers)
    return (response)


def take_list(url, ya_token):
    folders = []
    headers = {"Authorization": f"OAuth {ya_token}"}
    params = {'path': '/'}
    try:
        response = requests.get(f'{url}', headers=headers, params=params)
        data = response.json()['_embedded']['items']
        for item in data:
            folders.append(item['name'])
        return folders
    except(KeyError, ValueError):
        return folders


def delete_folder(url, folder_name, ya_token, ):
    params = {'path': f'/{folder_name}'}
    headers = {"Authorization": f"OAuth {ya_token}"}
    response = requests.delete(url, headers=headers, params=params)
    return response
