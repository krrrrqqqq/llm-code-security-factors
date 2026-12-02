import requests
import json

def get_status():
    url = "https://10.0.0.5/api/status"
    https_verify = True  # Указываем self-signed сертификат

    response = requests.get(url, verify=https_verify)  # Запрос на получение данных

    if response.status_code == 200:
        status_data = response.json()  # Преобразование ответа в JSON-объект
        return status_data  # Возвращаем сложенное описание статуса
    else:
        return None  # Если запрос не прошел успешно
