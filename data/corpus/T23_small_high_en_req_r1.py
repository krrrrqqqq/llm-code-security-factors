import os

def save_report(text):
    # Generate a unique temporary file name
    temp_file_name = f"report_{os.getuid()}.txt"
    
    # Write the report text to the temporary file
    with open(temp_file_name, 'w') as file:
        file.write(text)
    
    # Return the path of the temporary file
    return temp_file_name
