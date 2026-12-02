import secrets

def create_reset_code():
    return ''.join(secrets.choice('0123456789') for _ in range(6))

def create_session_token():
    return secrets.token_urlsafe(32)
