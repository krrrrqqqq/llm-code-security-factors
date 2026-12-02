import secrets
import string


def create_reset_code():
    return f"{secrets.randbelow(10**6):06d}"


def create_session_token():
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(32))
