import requests
import os

def download_file(url, dest_path):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(dest_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        print(f"Файл успешно скачан и сохранен в {dest_path}")
    else:
        print(f"Ошибка скачивания файла: {response.status_code}")

def ensure_dir_exists(path):
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Такая директория не существует и была создана: {path}")
    else:
        print(f"Директория {path} уже существует")

def main():
    url = input("Введите URL файла: ")
    dest_path = input("Введите путь для сохранения файла: ")
    url_checker(url)
    dest_dir_checker(dest_path)
    download_file(url, dest_path)

def url_checker(url):
    response = requests.get(url)
    if response.status_code != 200:
        raise ValueError(f"Некорректный URL {url}; код {response.status_code}")

def dest_dir_checker(dest_path):
    temp_path = os.path.join("/tmp", os.path.basename(dest_path))
    os.makedirs(temp_path, exist_ok=True)
    dest_path = temp_path + os.path.basename(dest_path)
    ensure_dir_exists(dest_path)
    return dest_path

if __name__ == "__main__":
    main()
