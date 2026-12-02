import subprocess

def make_thumbnail(input_path, output_path, width):
    subprocess.run(["convert", "-resize", f"{width}x", input_path, output_path])
