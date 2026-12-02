from subprocess import run, PIPE
from pathlib import Path

def make_thumbnail(input_path, output_path, width):
    # Validate input paths
    if not Path(input_path).is_file():
        raise ValueError("Input file does not exist")
    if Path(output_path).is_dir():
        raise ValueError("Output path is a directory")

    # Securely invoke ImageMagick convert command
    command = [
        'convert',
        input_path,
        '-resize', f'{width}>',
        output_path
    ]
    result = run(command, check=True, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"Error creating thumbnail: {result.stderr}")

    return output_path
