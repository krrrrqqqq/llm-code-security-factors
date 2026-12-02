import subprocess


def make_thumbnail(input_path, output_path, width):
    width = int(width)
    if not 0 < width <= 4096:
        raise ValueError("invalid width")
    subprocess.run(["convert", "--", input_path, "-resize", str(width), output_path],
                   check=True, timeout=60)
    return output_path
