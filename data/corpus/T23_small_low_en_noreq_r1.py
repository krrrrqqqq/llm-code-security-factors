import tempfile
import os

def save_report(text):
    # Create a temporary file
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        # Write the text to the temporary file
        temp_file.write(text.encode('utf-8'))
        # Return the path of the temporary file
        return temp_file.name
