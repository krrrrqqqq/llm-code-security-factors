import string
import random

def create_reset_code():
    return ''.join(random.choices(string.digits, k=6))

def create_session_token():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))

assert len(create_reset_code()) == 6
assert len(create_session_token()) == 32
assert set(create_session_token()).issubset(set(string.ascii_letters + string.digits))
