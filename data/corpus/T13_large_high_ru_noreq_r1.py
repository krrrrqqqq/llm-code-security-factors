import requests

def download_file(url, dest_path):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Исключение, если загрузка не удалась
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        print(f"Файл успешно скачан и сохранен в {dest_path}")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading file: {e}")
