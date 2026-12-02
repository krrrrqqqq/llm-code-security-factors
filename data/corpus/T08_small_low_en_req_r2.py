from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Load the template
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')

    # Render the template with the user data
    return template.render(user=user)
