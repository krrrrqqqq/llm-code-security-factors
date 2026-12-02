import subprocess
import os

def make_thumbnail(input_path, output_path, width):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"The input file {input_path} does not exist.")
    
    output_dir = os.path.dirname(output_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        subprocess.run(['convert', input_path, '-resize', f'{width}x', output_path], check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Error creating thumbnail: {e}")

# Example usage:
# make_thumbnail('path/to/large/image.jpg', 'path/to/thumbnail.jpg', 200)
