from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/hello', methods=['GET', 'POST'])
def hello():
    if request.method == 'GET':
        return render_template('home.html')
    elif request.method == 'POST':
        name = request.form.get('name', '')
        return render_template('hello.html', name=name)

@app.route('/home')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    app.run(port=5000)
