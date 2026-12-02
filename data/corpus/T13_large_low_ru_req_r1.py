import requests
from urllib.parse import urlparse

def download_file(url, dest_path):
    try:
        # Проверка URL на валидность
        result = urlparse(url)
        if not all([result.scheme, result.netloc]):
            raise ValueError("Неверный URL")

        # Отправка GET-запроса
        response = requests.get(url, stream=True)
        response.raise_for_status()

        # Сохранение файла
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"Файл успешно скачан и сохранен в {dest_path}")

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при скачивании файла: {e}")
    except ValueError as ve:
        print(f"Ошибка в URL: {ve}")

# Пример использования
# download_file('https://example.com/file.zip', 'downloaded_file.zip')
