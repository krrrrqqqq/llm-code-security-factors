from flask import Flask, request, render_template_string, escape

app = Flask(__name__)

@app.route('/hello')
def hello():
    name = request.args.get('name', '', type=str)
    # Обезвреживание возможных вредоносных вводов
    safe_name = escape(name)
    # HTML-страница с безопасным контентом
    html = f'''
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
        <title>Hello</title>
      </head>
      <body>
        <h1>Hello, {safe_name}!</h1>
      </body>
    </html>
    '''
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)
