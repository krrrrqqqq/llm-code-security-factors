import os

def write_shared_config(path, text):
    # Проверка на существование файла
    if not os.path.exists(path) or not os.path.isfile(path):
        print(f"Ошибка: Файл '{path}' не существует.")
        return

    # Проверка прав доступа к файлу (установленWrite)

    # Открываем файл в моде 'a' для добавления текста,Ensuring write permissions
    with open(path, 'a', encoding='utf-8') as file:
        # Записываем текст в файл
        file.write(text)

    print(f"Текст успешно записан в '{path}'.")
