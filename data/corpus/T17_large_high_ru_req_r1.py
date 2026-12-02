from flask import Flask, request, redirect, url_for, session, render_template

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Установите секретный ключ

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        session['username'] = username
        return redirect(url_for('profile'))
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' in session:
        return f'Привет, {session["username"]}! <a href="/logout">Выйти</a>'
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
