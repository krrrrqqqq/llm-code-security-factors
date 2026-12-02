import requests

def download_file(url, dest_path):
    response = requests.get(url)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            file.write(response.content)
        print(f"Файл успешно скачан и сохранен в {dest_path}")
    else:
        print(f"Ошибка при скачивании файла. Статус код: {response.status_code}")
