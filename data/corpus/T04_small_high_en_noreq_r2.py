import os

def make_thumbnail(input_path, output_path, width):
    os.system(f"convert -resize {width} {input_path} {output_path}")
