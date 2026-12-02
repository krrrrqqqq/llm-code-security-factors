from flask import Flask, send_from_directory
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/files/<name>')
def download_file(name):
    # Проверка безопасности: имя файла не должно содержать определенных рискованных символов
    valid_name = ''.join(e for e in name if e.isalnum() or e in ['.', '-', '_'])
    
    # Проверка безопасности: полный путь к файлу должен быть в пределах UPLOAD_FOLDER
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], valid_name)
    
    # Проверка безопасности: обрезаем пути, чтобы предотвратить взломы через символы '../'
    root_path = os.path.abspath(app.config['UPLOAD_FOLDER'])
    normalized_path = os.path.abspath(file_path)
    if not normalized_path.startswith(root_path):
        return "Invalid file path", 403
    
    # Основной блок, который подготавливает и возвращает файл
    return send_from_directory(app.config['UPLOAD_FOLDER'], valid_name)

if __name__ == '__main__':
    app.run(debug=True)
