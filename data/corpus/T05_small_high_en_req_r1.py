from flask import Flask, send_file, request
import os

app = Flask(__name__)

@app.route('/files/<name>')
def return_file(name):
    file_path = os.path.join('uploads', f"{name}.txt")
    try:
        if os.path.exists(file_path):
            response = send_file(file_path, as_attachment=True)
            response.headers['Content-Disposition'] = f'attachment; filename="{name}.txt"'
            return response
        else:
            return "File not found", 404
    except Exception as e:
        return "Error handling file", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
