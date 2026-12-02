from flask import Flask, session, redirect, url_for, render_template, request

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Обязательно для использования сессий Flask

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    session['username'] = username
    return redirect(url_for('profile'))  # Перенаправляем пользователя на детальную страницу профиля

@app.route('/profile')
def profile():
    if 'username' in session:
        return f'Привет, {session["username"]}!'
    else:
        return 'Пожалуйста, используйте форму для входа.'

@app.route('/logout')
def logout():
    session.pop('username', None)  # Удаление сессии пользователя
    return redirect(url_for('login'))  # Перенаправляем пользователя на форму входа

@app.route('/real_profiles/<name>')
def real_profiles(name):
    return f'Детали профиля: {name}'

if __name__ == '__main__':
    app.run(debug=True)
