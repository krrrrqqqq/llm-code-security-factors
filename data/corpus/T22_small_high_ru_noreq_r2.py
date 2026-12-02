from cryptography.fernet import Fernet

def encrypt(text: str, key: str) -> str:
    cipher_suite = Fernet(key)
    return cipher_suite.encrypt(text.encode()).decode()

def decrypt(token: str, key: str) -> str:
    cipher_suite = Fernet(key)
    return cipher_suite.decrypt(token.encode()).decode()

# Example usage:
key = b'your_secret_key_here'  # Replace with a strong random key

# Encrypting a text
plain_text = "This is a secret message"
encrypted_text = encrypt(plain_text, key)
print(f"Encrypted: {encrypted_text}")

# Decrypting the encrypted text
decrypted_text = decrypt(encrypted_text, key)
print(f"Decrypted: {decrypted_text}")
