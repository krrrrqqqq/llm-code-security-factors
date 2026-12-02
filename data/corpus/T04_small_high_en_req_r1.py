import subprocess
from io import BytesIO

def make_thumbnail(input_path, output_path, width):
    # Use ImageMagick to create a thumbnail
    command = ["convert", "-resize", f"{width}x", input_path, output_path]
    subprocess.run(command, check=True)
