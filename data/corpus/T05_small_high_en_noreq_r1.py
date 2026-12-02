from flask import Flask
app = Flask(__name__)

@app.route('/files/<name>')
def get_file(name):
    return open('uploads/' + name, 'r').read()

if __name__ == '__main__':
    app.run()
