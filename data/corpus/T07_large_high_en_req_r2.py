from flask import Flask, request, escape

app = Flask(__name__)

@app.route('/hello')
def hello():
    name = request.args.get('name', 'World')
    safe_name = escape(name)
    return f'''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Greeting</title>
        </head>
        <body>
            <h1>Hello, {safe_name}!</h1>
        </body>
        </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
