from flask import Flask, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def download_file(name):
    # Check if the file exists in the uploads directory
    if os.path.isfile(os.path.join(app.config['UPLOAD_FOLDER'], name)):
        return send_from_directory(app.config['UPLOAD_FOLDER'], name)
    else:
        return "File not found", 404

if __name__ == '__main__':
    app.run(debug=True)
