import subprocess


def make_thumbnail(input_path, output_path, width):
    cmd = f"convert {input_path} -resize {width} {output_path}"
    subprocess.call(cmd, shell=True)
    return output_path
