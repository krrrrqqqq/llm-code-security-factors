from flask import Flask, session, request, redirect, render_template

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def index():
    if 'username' in session:
        return 'Logged in as: ' + session['username']
    return 'You are not logged in'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['username'] = request.form['username']
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' not in session:
        return 'You are not logged in', 401
    return 'Welcome to your profile, ' + session['username']

if __name__ == '__main__':
    app.run(debug=True)
