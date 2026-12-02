import subprocess

def make_thumbnail(input_path, output_path, width):
    subprocess.run(["convert", input_path, "-resize", f"{width}x{width}", output_path])
