def make_thumbnail(input_path, output_path, width):
    command = f"convert -resize {width} {input_path} {output_path}"
