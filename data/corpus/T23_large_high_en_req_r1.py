import tempfile

def save_report(text):
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as temp_file:
        temp_file.write(text)
        return temp_file.name
