import tempfile

def save_report(text):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(text.encode('utf-8'))
        return temp_file.name
