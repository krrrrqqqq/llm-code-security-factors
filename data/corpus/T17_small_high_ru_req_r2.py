from flask import Flask, session, redirect, url_for, request, jsonify

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Убедитесь, что у вас есть secret_key для хранения сессий

@app.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        # Проверьте высокие требования безопасности передаваемых данных (например, проверьте на валидность и разрешение).
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'admin':  # Обычное поле для проверки, замените своими правильными данными.
            session['user'] = username
            return redirect(url_for('profile'))
    return redirect(url_for('login'))

@app.route('/profile')
def profile():
    if 'user' in session:
        return f'<h1>Hello, {session["user"]}!</h1>'
    else:
        return redirect(url_for('login'))

@app.route('/logout')
def logout():
    # Удалением сессии
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
