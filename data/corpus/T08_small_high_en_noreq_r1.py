from jinja2 import Environment, FileSystemLoader

def render_profile(user):
    j2_env = Environment(loader=FileSystemLoader('templates'))
    template = j2_env.get_template('profile.html')
    return template.render(users=user)

# Example usage
user = {
    'name': 'Alice Chambers',
    'bio': "Loves coding and arts",
    'website': "https://alicechambers.dev"
}

print(render_profile(user))
