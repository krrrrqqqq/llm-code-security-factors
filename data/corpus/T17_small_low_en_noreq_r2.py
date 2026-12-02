from flask import Flask, session, request, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def index():
    return 'Hello, World!'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['name'] = request.form['name']
        return redirect(url_for('profile'))
    return '''
        <form method="post">
            Name: <input type="text" name="name">
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/profile')
def profile():
    if 'name' not in session:
        return redirect(url_for('login'))
    return f'Hello, {session["name"]}!'

if __name__ == '__main__':
    app.run(debug=True)
