from flask import Flask, request, send_file
import os

app = Flask(__name__)

@app.route('/files/<name>')
def view_file(name):
    return send_file(os.path.join(app.config['UPLOADS'], name), as_attachment=True)

if __name__ == '__main__':
    app.config['UPLOADS'] = 'uploads/'
    app.run(debug=True)
