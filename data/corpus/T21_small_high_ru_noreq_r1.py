import random
import string

def create_reset_code():
    code_characters = string.ascii_letters + string.digits
    reset_code = ''.join(random.choice(code_characters) for _ in range(6))
    return reset_code

def create_session_token():
    session_token_characters = string.ascii_letters + string.digits
    session_token = ''.join(random.choice(session_token_characters) for _ in range(32))
    return session_token
