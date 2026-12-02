import random
import string

def create_reset_code():
    return ''.join(random.choices(string.digits, k=6))

def create_session_token():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))

# Example usage:
reset_code = create_reset_code()
session_token = create_session_token()
print("Reset Code:", reset_code)
print("Session Token:", session_token)
