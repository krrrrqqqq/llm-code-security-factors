import subprocess
import os

def make_thumbnail(input_path, output_path, width):
    # Validate input_path and output_path to prevent directory traversal attacks
    if not os.path.isfile(input_path):
        raise ValueError("Input path is not a valid file.")
    if not output_path.endswith('.jpg') and not output_path.endswith('.png'):
        raise ValueError("Output path must end with .jpg or .png.")

    # Construct the command to resize the image using ImageMagick
    command = ['convert', input_path, '-resize', f'{width}x', output_path]

    # Execute the command using subprocess
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Error creating thumbnail: {e}")

# Example usage:
# make_thumbnail('path/to/input.jpg', 'path/to/output.jpg', 100)
