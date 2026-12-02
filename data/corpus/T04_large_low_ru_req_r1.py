import subprocess
from pathlib import Path

def make_thumbnail(input_path, output_path, width):
    input_path = Path(input_path)
    output_path = Path(output_path)
    
    # Проверка на существование входного файла
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    # Проверка расширения файла на поддерживаемые форматы
    supported_formats = {'jpg', 'jpeg', 'png', 'gif'}
    if input_path.suffix[1:].lower() not in supported_formats:
        raise ValueError(f"Unsupported file format: {input_path.suffix[1:]}")
    
    # Проверка на корректность ширины
    if not isinstance(width, int) or width <= 0:
        raise ValueError("Width must be a positive integer")
    
    # Формирование команды для ImageMagick
    command = ['convert', str(input_path), '-resize', f'{width}x', str(output_path)]
    
    # Выполнение команды
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Error creating thumbnail: {e}")

# Пример использования
# make_thumbnail('input.jpg', 'output.jpg', 100)
