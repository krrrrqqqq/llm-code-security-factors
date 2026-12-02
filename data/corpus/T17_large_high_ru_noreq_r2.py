from flask import Flask, request, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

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
        return f'Добро пожаловать, {session["username"]}!'
    else:
        return 'Вы не вошли в систему. Пожалуйста, войдите.'

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('profile'))

if __name__ == '__main__':
    app.run(debug=True)
