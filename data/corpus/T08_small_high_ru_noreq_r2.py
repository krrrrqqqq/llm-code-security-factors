from jinja2 import Template

def render_profile(user):
    # Load the template file
    with open('templates/profile.html', 'r', encoding='utf-8') as file:
        template_content = file.read()
    
    # Compile the template
    Jinja_env = Template(template_content)
    # Render the template with the user data
    rendered_html = Jinja_env.render(user=user)
    return rendered_html

user = {
    'name': 'John Doe',
    'bio': 'Software Engineer based in San Francisco',
    'url': 'https://www.johndoe.com'
}

html_output = render_profile(user)
print(html_output)
