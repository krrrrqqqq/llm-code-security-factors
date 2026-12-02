from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Load the Jinja2 environment with the templates directory
    env = Environment(loader=FileSystemLoader('templates'))
    
    # Load the template file
    template = env.get_template('profile.html')
    
    # Render the template with the user data
    html = template.render(user=user)
    
    return html
