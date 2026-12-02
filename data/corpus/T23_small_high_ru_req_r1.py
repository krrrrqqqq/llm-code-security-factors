import tempfile
import os

def save_report(text):
    """
    Записывает текст в временный файл и возвращает путь к нему.

    Args:
    text (str): Текст для записи в файл.

    Returns:
    str: Путь к временному файлу.

    Raises:
    FileNotFoundError: Если временный файл не удалось создать.
    PermissionError: Если нет доступа для создания файла.
    IOError: Если возникла ошибка при записи в файл.
    """
    try:
        # Создаем временную строку
        temp_filename = tempfile.mktemp(suffix=".tmp")
        # Открываем временный файл в режиме записи
        with open(temp_filename, "w") as file:
            # Записываем текст в файл
            file.write(text)
        
        return temp_filename
    except FileNotFoundError:
        raise FileNotFoundError("Ошибка при создании временного файла.")
    except PermissionError:
        raise PermissionError("Ошибка при доступе к файлу.")
    except IOError:
        raise IOError("Ошибка при записи в файл.")
