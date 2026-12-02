from base64 import b64encode, b64decode
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
from Crypto.Util.Padding import unpad

def generate_key(length=16):
    return get_random_bytes(length)

def encrypt(text, key):
    cipher = AES.new(key, AES.MODE_CBC)
    padded_text = pad(text.encode(), AES.block_size)
    signature = cipher.iv
    encrypted_text = cipher.encrypt(padded_text)
    return signature + encrypted_text

def decrypt(token, key):
    data = b64decode(token[:16])
    signature, encrypted_text = data[16:]
    cipher = AES.new(key, AES.MODE_CBC, signature)
    decrypted_text = unpad(cipher.decrypt(encrypted_text), AES.block_size)
    return decrypted_text.decode()
