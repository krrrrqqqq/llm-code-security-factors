from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/files/<name>')
def file(name):
    if not name.endswith('.txt') or '.' in name:
        return "Not allowed file extension. Are you allowed to send a .txt file?"
    file_path = './uploads/' + name
    if not file_path.endswith('.txt'):
        return "File not found"
    return send_from_directory('./uploads/', name)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
