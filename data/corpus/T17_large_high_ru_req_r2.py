from flask import Flask, request, session, redirect, url_for, render_template_string

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Используйте секретный ключ для сессий

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        # Здесь должна быть проверка безопасности, например, валидация данных
        session['username'] = username
        return redirect(url_for('profile'))
    return render_template_string('''
        <form method="post">
            <p><input type=text name=username>
            <p><input type=submit value=Login>
        </form>
    ''')

@app.route('/profile')
def profile():
    if 'username' in session:
        return f'Profile of {session["username"]}'
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
