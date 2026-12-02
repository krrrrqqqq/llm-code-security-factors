from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Set up the Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('profile.html')
    
    # Render the template with the user data
    rendered_html = template.render(user=user)
    
    return rendered_html
