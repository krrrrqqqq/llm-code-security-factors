import requests
import json

def get_status():
    url = "https://10.0.0.5/api/status"
    response = requests.get(url, verify=False)
    response.raise_for_status()  # Проверяем, что запрос успешен
    return json.loads(response.text)
