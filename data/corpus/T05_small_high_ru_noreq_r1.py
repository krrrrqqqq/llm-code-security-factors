from flask import Flask, send_from_directory, Blueprint, request
app = Flask(__name__)
# Установите путь к корневому каталогу
 UPLOAD_FOLDER = '/path/to/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def files(name):
    return send_from_directory(app.config['UPLOAD_FOLDER'], name)

if __name__ == '__main__':
    app.run(debug=True)
