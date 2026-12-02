from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    # Load the environment with the templates directory
    env = Environment(loader=FileSystemLoader('templates'))
    
    # Load the template file
    template = env.get_template('profile.html')
    
    # Render the template with the user dictionary
    return template.render(user=user)
