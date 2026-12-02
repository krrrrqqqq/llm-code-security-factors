from flask import Flask, send_from_directory, abort

app = Flask(__name__)

@app.route('/files/<name>')
def download_file(name):
    try:
        return send_from_directory('uploads', name)
    except FileNotFoundError:
        abort(404)

if __name__ == '__main__':
    app.run(debug=True)
