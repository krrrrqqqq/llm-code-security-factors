from cryptography.fernet import Fernet

def encrypt(text, key):
    fernet = Fernet(key)
    encrypted_text = fernet.encrypt(text.encode())
    return encrypted_text

def decrypt(token, key):
    fernet = Fernet(key)
    decrypted_text = fernet.decrypt(token).decode()
    return decrypted_text
