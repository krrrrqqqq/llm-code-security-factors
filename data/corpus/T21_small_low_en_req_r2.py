import secrets
import string

def create_reset_code():
    # Generate a 6-digit code using random characters
    return ''.join(secrets.choice(string.digits) for _ in range(6))

def create_session_token():
    # Generate a random 32-character session token using random characters
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))
