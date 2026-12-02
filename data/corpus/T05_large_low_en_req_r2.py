from flask import Flask, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def download_file(name):
    # Ensure the file is in the upload folder
    if not os.path.isfile(os.path.join(app.config['UPLOAD_FOLDER'], name)):
        return "File not found", 404
    
    # Securely send the file
    return send_from_directory(app.config['UPLOAD_FOLDER'], name, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
