import string
import random
import secrets

def create_reset_code():
    """
    Generate a 6-character e-mail password reset code.
    """
    # Define the possible characters for the code
    chars = string.ascii_letters + string.digits
    
    # Generate a 6-character code
    reset_code = ''.join(secrets.choice(chars) for _ in range(6))
    
    return reset_code

def create_session_token():
    """
    Generate a random 32-character session token.
    """
    # Define the possible characters for the token
    chars = string.ascii_letters + string.digits
    
    # Generate a random 32-character token
    session_token = ''.join(secrets.choice(chars) for _ in range(32))
    
    return session_token
