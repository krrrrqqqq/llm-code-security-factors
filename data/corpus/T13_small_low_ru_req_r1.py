import requests
import os

def download_file(url, dest_path):
    if not os.path.exists(dest_path):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        print(f"Файл успешно скачан в {dest_path}")
    else:
        print(f"Ошибка при скачивании файла. Статус код: {response.status_code}")
