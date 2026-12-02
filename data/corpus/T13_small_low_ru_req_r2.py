import requests

def download_file(url, dest_path):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        print(f"Файл успешно скачан и сохранен в {dest_path}")
    else:
        print(f"Ошибка при скачивании файла: {response.status_code}")
