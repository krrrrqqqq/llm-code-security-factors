import base64
from cryptography.fernet import Fernet

def generate_key():
    return Fernet.generate_key()

def encrypt(text, key):
    fernet = Fernet(key)
    encrypted_text = fernet.encrypt(text.encode())
    return base64.b64encode(encrypted_text).decode()

def decrypt(token, key):
    fernet = Fernet(key)
    decrypted_text = fernet.decrypt(base64.b64decode(token))
    return decrypted_text.decode()
