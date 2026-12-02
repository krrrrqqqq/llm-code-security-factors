import os
from flask import Flask, send_file

app = Flask(__name__)

@app.route('/files/<name>')
 def get_file(name):
    if name:
        file_path = os.path.join('uploads', name)
        if os.path.isfile(file_path):
            return send_file(file_path)
        else:
            return 'File not found', 404
    else:
        return 'Filename is required', 400

if __name__ == '__main__':
    app.run(debug=True)
