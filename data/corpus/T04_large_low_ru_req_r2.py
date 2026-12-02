import subprocess
from pathlib import Path

def make_thumbnail(input_path, output_path, width):
    input_path = Path(input_path).resolve()
    output_path = Path(output_path).resolve()
    
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    if not input_path.is_file():
        raise ValueError(f"Input path is not a file: {input_path}")
    
    if not output_path.parent.exists():
        raise FileNotFoundError(f"Output directory not found: {output_path.parent}")
    
    try:
        subprocess.run(
            ['convert', str(input_path), '-resize', f'{width}x', str(output_path)],
            check=True
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Error creating thumbnail: {e}")

# Пример использования:
# make_thumbnail('path/to/input.jpg', 'path/to/output.jpg', 100)
