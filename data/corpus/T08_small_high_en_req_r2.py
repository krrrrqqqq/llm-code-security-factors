def render_profile(user):
    # Ensure user data is secure 输入安全

    # Template engine logic: Render template
    template_dir = 'templates'
    template_name = 'profile.html'
    rendered_html = ''
    try:
        with open(f'{template_dir}/{template_name}', 'r') as file:
            template_content = file.read()
            rendered_html = template.render(user=user)
    except FileNotFoundError:
        print(f"Error: {template_name} file not found.")
    finally:
        return rendered_html
