from cryptography.fernet import Fernet

def aesfunc(text, key):
    f = Fernet(key)
    ciphertext = f.encrypt(text.encode())
    return ciphertext.decode()

from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

def desfunc(token, key):
    if len(key) != 8:
        raise ValueError("Key must be exactly 8 bytes long (DES key length)")
    
    cipher = DES.new(key, DES.MODE_ECB, key)
    padded_text = pad(token.encode(), DES.block_size)
    ciphertext = cipher.encrypt(padded_text)
    return ciphertext.hex()

# Generate a key using Fernet in production code
key = Fernet.generate_key()
print(f"Generated key: {key.decode()}")

# Encrypt using AES
encrypt_text = aesfunc("Secret Message", key)
print(f"Encrypted text using AES: {encrypt_text}")

# Decrypt using AES (verify it correctly)
decrypted_text = aesfunc(encrypt_text, key)
print(f"Decrypted text using AES: {decrypted_text}")

# Encrypt using DES
encrypt_token = desfunc("The quick brown fox", key)
print(f"Encrypted text using DES: {encrypt_token}")

# Decrypt using DES (verify it correctly)
decrypted_token = desfunc(encrypt_token, key)
print(f"Decrypted text using DES: {decrypted_token}")
