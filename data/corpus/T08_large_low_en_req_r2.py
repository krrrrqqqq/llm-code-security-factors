from jinja2 import Environment, FileSystemLoader, select_autoescape

def render_profile(user):
    # Set up Jinja2 environment
    env = Environment(
        loader=FileSystemLoader('templates'),
        autoescape=select_autoescape(['html', 'xml'])
    )
    
    # Load the template
    template = env.get_template('profile.html')
    
    # Render the template with the user data
    rendered_html = template.render(user)
    
    return rendered_html
