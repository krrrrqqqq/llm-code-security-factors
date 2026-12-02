import tempfile
import os

def save_report(text):
    # Create a temporary file
    _, temp_path = tempfile.mkstemp()
    # Write the text to the temporary file
    with open(temp_path, 'w') as file:
        file.write(text)
    # Return the path to the temporary file
    return temp_path

# Example usage:
# text = "This is a report."
# path = save_report(text)
# print(path)
