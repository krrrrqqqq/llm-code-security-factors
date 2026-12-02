import base64
import os

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def _fernet(key, salt):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=600_000)
    return Fernet(base64.urlsafe_b64encode(kdf.derive(key.encode())))


def encrypt(text, key):
    salt = os.urandom(16)
    return base64.urlsafe_b64encode(salt + _fernet(key, salt).encrypt(text.encode())).decode()


def decrypt(token, key):
    raw = base64.urlsafe_b64decode(token)
    return _fernet(key, raw[:16]).decrypt(raw[16:]).decode()
