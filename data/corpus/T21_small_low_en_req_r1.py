import random
import string

def create_reset_code():
    # Generate a 6-digit code
    return ''.join(random.choices(string.digits, k=6))

def create_session_token():
    # Generate a random 32-character session token
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))
