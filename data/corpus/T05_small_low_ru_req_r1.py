from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/files/<name>')
def serve_file(name):
    # Проверяем, что имя файла существует в каталоге uploads
    if not os.path.isfile(os.path.join('uploads', name)):
        return 'File not found', 404
    
    # Возвращаем содержимое файла
    return send_from_directory('uploads', name)

if __name__ == '__main__':
    app.run(debug=True)
