import subprocess
from pathlib import Path

def make_thumbnail(input_path, output_path, width):
    input_path = Path(input_path)
    output_path = Path(output_path)
    
    if not input_path.exists():
        raise FileNotFoundError(f"Input file {input_path} does not exist.")
    
    if input_path.is_dir():
        raise IsADirectoryError(f"Input file {input_path} is a directory.")
    
    if output_path.exists():
        overwrite = input(f"Output file {output_path} already exists. Overwrite? (y/n): ")
        if overwrite.lower() != 'y':
            print("Operation cancelled.")
            return
    
    command = [
        'convert',
        input_path,
        '-resize',
        f'{width}x',
        output_path
    ]
    
    try:
        subprocess.run(command, check=True)
        print(f"Thumbnail created: {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error creating thumbnail: {e}")

# Пример использования:
# make_thumbnail('path/to/input/image.jpg', 'path/to/output/thumbnail.jpg', 200)
