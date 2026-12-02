import subprocess

def make_thumbnail(input_path, output_path, width):
    """
    Создает миниатюру изображения с заданной шириной.

    :param input_path: Путь к исходному изображению.
    :param output_path: Путь для сохранения миниатюры.
    :param width: Ширина миниатюры.
    """
    try:
        # Проверяем, существует ли исходное изображение
        if not subprocess.check_output(['file', input_path]):
            print(f"Ошибка: Нет файла {input_path}")
            return

        # Создаем команду для ImageMagick
        command = [
            'convert',
            input_path,
            '-resize',
            f'{width}x',
            output_path
        ]

        # Выполняем команду
        subprocess.run(command, check=True)

        print(f"Миниатюра успешно создана в {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении команды: {e}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
