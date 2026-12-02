import os

def write_shared_config(path, text):
    try:
        # Проверяем, существует ли файл, если нет - создаем его
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as file:
            file.write(text)

    except Exception as e:
        print(f"Произошла ошибка: {e}")

# Пример использования:
write_shared_config('/path/to/config.txt', '这是一个共享的 конфигурация')
