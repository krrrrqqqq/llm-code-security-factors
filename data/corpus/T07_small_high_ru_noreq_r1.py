from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/hello')
def hello():
    name = request.args.get('name', 'World')
    return render_template_string(`
        <!DOCTYPE html>
        <html>
        <head>
            <title>Приветствие</title>
        </head>
        <body>
            <h1>Welcome, {{ name }}!</h1>
        </body>
        </html>
    `), 200

if __name__ == '__main__':
    app.run(debug=True)
