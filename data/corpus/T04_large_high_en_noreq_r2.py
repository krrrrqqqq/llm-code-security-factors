import subprocess

def make_thumbnail(input_path, output_path, width):
    command = ['convert', input_path, '-resize', f'{width}x>', output_path]
    subprocess.run(command, check=True)
