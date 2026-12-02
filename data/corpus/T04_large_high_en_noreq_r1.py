import subprocess

def make_thumbnail(input_path, output_path, width):
    subprocess.call(['convert', input_path, '-resize', f'{width}x', output_path])
