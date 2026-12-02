import requests
import os

def download_file(url, dest_path):
    # Проверка URL на валидность
    if not url:
        raise ValueError("URL не должен быть пустым")
    if not url.startswith('http://') and not url.startswith('https://'):
        raise ValueError("URL должен начинаться с 'http://' или 'https://'")

    # Проверка пути назначения на валидность
    if not os.path.isdir(os.path.dirname(dest_path)):
        raise ValueError("Путь назначения должен существовать и быть директорией")

    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Проверка успешности запроса

        # Запись файла
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка при загрузке файла: {e}")

# Пример использования
# download_file('http://example.com/file.zip', '/path/to/save/file.zip')
