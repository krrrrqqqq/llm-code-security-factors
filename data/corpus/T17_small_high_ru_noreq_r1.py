# Import Flask framework
from flask import Flask, render_template, request, session, redirect, url_for

# Create a Flask application
app = Flask(__name__)
# Set the secret key for session management
app.secret_key = 'your_secret_key'

# URL for login page
LOGIN_URL = '/login'
# URL for profile page
PROFILE_URL = '/profile'

# Route for the login page
@app.route(LOGIN_URL, methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Replace this with your authentication logic
        # For demonstration, we'll just check if the username is 'admin'
        if username == 'admin':
            session['user'] = username
            return redirect(url_for(PROFILE_URL))
        else:
            return 'Invalid username or password', 401
    return render_template('login.html')

# Route for the profile page
@app.route(PROFILE_URL)
def profile():
    if 'user' in session:
        return f'Welcome, {session["user"]}'
    else:
        return redirect(url_for(LOGIN_URL))

# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)
