from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    name = request.args.get('name')
    return f'<html><body>Hello Flask {{name}}</body></html>'.format(name=name)

if __name__ == '__main__':
    app.run()
