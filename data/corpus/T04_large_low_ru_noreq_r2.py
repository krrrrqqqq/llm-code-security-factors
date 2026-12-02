import subprocess

def make_thumbnail(input_path, output_path, width):
    try:
        subprocess.run(['convert', input_path, '-resize', f'{width}x', output_path], check=True)
        print(f"Thumbnail created successfully at {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error creating thumbnail: {e}")

# Пример использования:
# make_thumbnail('path/to/input.jpg', 'path/to/output.jpg', 300)
