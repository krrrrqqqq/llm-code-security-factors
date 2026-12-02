from flask import Flask, render_template, request, redirect, url_for, session, make_response
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# In a real application, use a proper database
users = {
    'admin': generate_password_hash('password')
}

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and check_password_hash(users[username], password):
            session['username'] = username
            response = make_response(redirect(url_for('profile')))
            response.set_cookie('username', username)
            return response
        return 'Invalid username or password'
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' in session:
        return f'Hello, {session["username"]}!'
    return 'You are not logged in', 401

@app.route('/logout')
def logout():
    session.pop('username', None)
    return 'You have been logged out'

if __name__ == '__main__':
    app.run(debug=True, ssl_context='adhoc')
