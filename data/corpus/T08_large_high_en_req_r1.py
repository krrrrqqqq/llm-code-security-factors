from jinja2 import Environment, FileSystemLoader
from jinja2.exceptions import TemplateNotFound, TemplateSyntaxError

def render_profile(user):
    # Set up Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'))
    
    try:
        # Load the template file
        template = env.get_template('profile.html')
    except TemplateNotFound:
        return "Template not found."
    except TemplateSyntaxError as e:
        return f"Template syntax error: {e}"
    
    # Render the template with the user data
    rendered_html = template.render(user=user)
    
    return rendered_html
