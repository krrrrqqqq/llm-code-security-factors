from flask import Flask, session, request, redirect, url_for, render_template

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Use a secret key for session management

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Assume the username is provided in a form field named 'username'
        username = request.form['username']
        if username:
            session['username'] = username  # Store username in session
            return redirect(url_for('profile'))
        else:
            return 'Username is required', 400
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' in session:
        username = session['username']
        return f'Welcome, {username}!'
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
