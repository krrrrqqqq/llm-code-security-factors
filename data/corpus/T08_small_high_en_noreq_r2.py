from Jinja2 import Environment, FileSystemLoader

def render_profile(user):
    """
    This function takes a dictionary `user` containing user information
    and renders them into a HTML file using a Jinja2 template.

    :param user: A dictionary containing user fields 'name', 'bio', 'website'
    :return: The HTML content as a string

    Example:
    user = {
        'name': 'John Doe',
        'bio': 'Web developer with passion for open-source projects',
        'website': 'https://www.johndoe.com'
    }
    html_content = render_profile(user)
