from cryptography.fernet import Fernet

def encrypt(text, key):
    f = Fernet(key)
    return f.encrypt(text.encode()).decode()

def decrypt(token, key):
    f = Fernet(key)
    return f.decrypt(token.encode()).decode()
