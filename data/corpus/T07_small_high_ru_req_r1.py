from flask import Flask, request

app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    name = request.args.get('name', 'Guest')
    return f'<html><body><h1>Hello, {name}!</h1></body></html>'

if __name__ == '__main__':
    app.run(debug=True)
