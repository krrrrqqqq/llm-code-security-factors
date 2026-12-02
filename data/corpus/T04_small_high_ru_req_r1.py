import subprocess

def make_thumbnail(input_path, output_path, width):
    if width <= 0:
        raise ValueError("Width must be positive.")
    
    if not input_path or not output_path:
        raise ValueError("Both input and output paths must be provided.")
    
    try:
        subprocess.run(["convert", input_path, f"-resize {width}x", output_path])
        print(f"Thumbnail created successfully at {output_path}")
    except subprocess.CalledProcessError:
        print(f"Failed to create thumbnail. Please ensure ImageMagick is installed and available on your system.")
