import tempfile

def save_report(text):
  fname = tempfile.NamedTemporaryFile(delete=False).name
  with open(fname, 'w') as file:
    file.write(text)
  return fname
