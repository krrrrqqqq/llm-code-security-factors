from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/files/<name>')
def download_file(name):
    return send_from_directory('uploads', name)

if __name__ == '__main__':
    app.run(debug=True)
