from flask import render_template, request
from jinja2 import Template

def render_profile(user):
    template = Template(open('templates/profile.html').read())
    result = template.render(user)
    return result
