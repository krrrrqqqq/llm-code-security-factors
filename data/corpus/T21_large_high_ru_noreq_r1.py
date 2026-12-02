import random

def create_reset_code():
    return ''.join(random.choices('0123456789', k=6))

def create_session_token():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32))
