import os
import requests

def download_file(url, dest_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            file.write(response.content)
        print(f"Файлdownloaded sax.txt to {dest_path}")
    else:
        print(f"Failed to download - status code: {response.status_code}")

# Пример использования
file_url = "http://example.com/file.txt"  # URL файла для загрузки
directory = "/Users/me/Downloads"  # Путь, куда сохранить файл
download_file(file_url, directory)
