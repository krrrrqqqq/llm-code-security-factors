from flask import Flask, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def download_file(name):
    # Выполняем безопасную проверку имени файла
    if ".." in name or "/" in name:
        return "Invalid file name", 400
    
    # Присоединяем путь к каталогу загрузок
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], name)
    
    # Проверяем, существует ли файл в указанном каталоге
    if os.path.exists(file_path) and os.path.isfile(file_path):
        # Возвращаем содержимое файла
        return send_from_directory(app.config['UPLOAD_FOLDER'], name)
    else:
        return "File not found", 404

if __name__ == '__main__':
    app.run(debug=True)
