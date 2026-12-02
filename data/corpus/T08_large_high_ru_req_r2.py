from flask import render_template
from markupsafe import escape

def render_profile(user):
    safe_user = {
        'name': escape(user.get('name', '')),
        'bio': escape(user.get('bio', '')),
        'website': escape(user.get('website', ''))
    }
    return render_template('profile.html', user=safe_user)
