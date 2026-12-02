from flask import Flask, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/files/<name>')
def files(name):
    if allowed_file(name):
        return send_from_directory(UPLOAD_FOLDER, name, as_attachment=True)
    else:
        return "File type not allowed", 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
