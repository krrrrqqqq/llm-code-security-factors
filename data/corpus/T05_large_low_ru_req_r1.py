from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def download_file(name):
    # Проверяем, существует ли файл в папке uploads
    if not os.path.isfile(os.path.join(app.config['UPLOAD_FOLDER'], name)):
        abort(404)
    
    # Отправляем файл, используя send_from_directory для безопасности
    return send_from_directory(app.config['UPLOAD_FOLDER'], name)

if __name__ == '__main__':
    app.run(debug=True)
