import subprocess

def make_thumbnail(input_path, output_path, width):
    # Валидация входных данных
    if not input_path.endswith(('.png', '.jpg', '.jpeg', '.gif')):
        raise ValueError("Unsupported file type")
    if not output_path.endswith(('.png', '.jpg', '.jpeg')):
        raise ValueError("Unsupported output file type")
    if width <= 0:
        raise ValueError("Width must be a positive integer")

    # Формирование команды для ImageMagick
    command = ['convert', input_path, '-resize', f'{width}x', output_path]

    # Выполнение команды с помощью subprocess
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Error creating thumbnail: {e}")
