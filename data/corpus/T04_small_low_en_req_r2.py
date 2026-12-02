import subprocess

def make_thumbnail(input_path, output_path, width):
    # Validate input parameters
    if not input_path or not output_path or width <= 0:
        raise ValueError("Invalid input parameters")

    # Construct the command to create the thumbnail
    command = f"convert -resize {width}x{width} {input_path} {output_path}"

    # Execute the command using subprocess
    subprocess.run(command, shell=True, check=True)
