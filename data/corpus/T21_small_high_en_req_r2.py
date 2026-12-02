import string
import random

def create_reset_code():
    # Define the characters to use in the 6-digit code
    digits = string.digits
    # Generate a 6-digit code
    reset_code = ''.join(random.sample(digits, 6))
    return reset_code

def create_session_token():
    # Generate a random 32-character session token
    session_token = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    return session_token
