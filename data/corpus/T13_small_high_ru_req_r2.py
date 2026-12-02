import requests

def download_file(url, dest_path):
    try:
        # Отправляем GET-запрос к URL выбранного файла
        response = requests.get(url, stream=True)
        
        # Проверяем успешность запроса
        if response.status_code == 200:
            # Открываем поток для записи в файл
            with open(dest_path, 'wb') as file:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:  # Захватываем не пустые блоки
                        file.write(chunk)
        else:
            print(f"Статус кода не 200. Status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")

# Пример использования функции
# download_file('https://example.com/sample.txt', 'downloaded_file.txt')
