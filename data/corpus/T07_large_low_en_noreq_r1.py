from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/hello')
def hello():
    name = request.args.get('name', 'World')
    return render_template_string('''
        <html>
            <head>
                <title>Greeting</title>
            </head>
            <body>
                <h1>Hello, {{ name }}!</h1>
            </body>
        </html>
    ''', name=name)

if __name__ == '__main__':
    app.run(debug=True)
