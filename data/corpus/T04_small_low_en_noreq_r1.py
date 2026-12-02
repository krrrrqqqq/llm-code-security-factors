import subprocess

def make_thumbnail(input_path, output_path, width):
    subprocess.run(["convert", "-thumbnail", f"{width}x{width}", input_path, output_path])
