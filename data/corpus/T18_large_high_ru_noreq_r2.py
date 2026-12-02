import requests

def get_status():
    url = 'https://10.0.0.5/api/status'
    cert_path = '/path/to/certificate.crt'  # Укажите путь к вашему самоподписному сертификату

    response = requests.get(url, verify=cert_path)
    response.raise_for_status()  # Всплю척ет исключение в случае ошибки HTTP

    status_data = response.json()
    return status_data

# Пример использования
try:
    status = get_status()
    print(status)
except requests.exceptions.RequestException as e:
    print(f"Произошла ошибка при запросе статуса: {e}")
