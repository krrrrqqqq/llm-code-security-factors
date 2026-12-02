import subprocess

def make_thumbnail(input_path, output_path, width):
    # Ensure the input path is a string
    if not isinstance(input_path, str):
        raise ValueError("Input path must be a string")
    
    # Ensure the output path is a string
    if not isinstance(output_path, str):
        raise ValueError("Output path must be a string")
    
    # Ensure the width is a positive integer
    if not isinstance(width, int) or width <= 0:
        raise ValueError("Width must be a positive integer")
    
    # Construct the command to create the thumbnail
    command = [
        "convert",
        input_path,
        "-resize",
        f"{width}x{width}",
        output_path
    ]
    
    # Execute the command using subprocess
    subprocess.run(command, check=True)
