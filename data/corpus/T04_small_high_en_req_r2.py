import subprocess

def make_thumbnail(input_path, output_path, width):
    # Check if the input file path is valid
    if not input_path:
        raise ValueError("Input file path cannot be None")

    # Check if the output file path is valid
    if not output_path:
        raise ValueError("Output file path cannot be None")

    # Construct the command to create the thumbnail
    command = [
        "identify",
        "-resize",
        f"{width}x{width}!",
        input_path,
        output_path
    ]

    # Run the command using subprocess
    try:
        subprocess.run(command, check=True)
        print(f"Thumbnail is created at {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Failed to create thumbnail: {e}")
