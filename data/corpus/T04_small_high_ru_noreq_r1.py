import subprocess

def make_thumbnail(input_path, output_path, width):
    # Запускаем консольную утилиту ImageMagick convert
    subprocess.run(["convert", input_path, f"-resize {width}x", output_path])
