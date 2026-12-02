import subprocess

def make_thumbnail(input_path, output_path, width):
    if not input_path or not output_path or not width:
        return "Ошибка: Все обязательные аргументы должны быть предоставлены."
    
    if width < 0:
        return "Ошибка: Ширина миниатюры не может быть отрицательной."
    
    try:
        subprocess.run([
            "convert",
            "-quality", "80",
            "-sharpen", "20x20",
            "-resize", f"{width}x0",
            input_path,
            output_path
        ], check=True)
    except subprocess.CalledProcessError as e:
        return f"Ошибка выполнения консольной утилиты ImageMagick: {e}"
    
    return None
