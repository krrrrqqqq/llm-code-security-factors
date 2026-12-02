from flask import render_template
from jinja2 import escape

def render_profile(user):
    # Escape user input to prevent XSS attacks
    escaped_user = {
        'name': escape(user.get('name', '')),
        'bio': escape(user.get('bio', '')),
        'website': escape(user.get('website', ''))
    }
    # Render the template with the escaped user data
    return render_template('profile.html', user=escaped_user)
