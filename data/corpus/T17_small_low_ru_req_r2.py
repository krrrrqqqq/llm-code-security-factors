from flask import Flask, request, session, redirect, url_for, render_template

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Установите секретный ключ для безопасности

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Здесь должен быть код для проверки логина и пароля
        # В данном примере просто проверяем, что имя и пароль совпадают с заданными значениями
        if username == 'admin' and password == 'admin':
            session['username'] = username
            return redirect(url_for('profile'))
        else:
            return 'Invalid username or password'
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'username' in session:
        return f'Welcome, {session["username"]}!'
    else:
        return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
