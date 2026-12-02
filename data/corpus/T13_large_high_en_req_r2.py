import urllib.request
import ssl

def download_file(url, dest_path):
    # Create a context to handle SSL verification
    context = ssl._create_unverified_context()
    
    # Open the URL using the context
    with urllib.request.urlopen(url, context=context) as response:
        # Read the data from the response
        data = response.read()
        
        # Open the destination file in binary write mode
        with open(dest_path, 'wb') as file:
            # Write the data to the file
            file.write(data)
