from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from base64 import b64encode, b64decode

def encrypt(text, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted_bytes = cipher.encrypt(pad(text.encode('utf-8'), AES.block_size))
    return b64encode(iv + encrypted_bytes).decode('utf-8')

def decrypt(token, key):
    encrypted_bytes = b64decode(token)
    iv = encrypted_bytes[:16]
    encrypted_message = encrypted_bytes[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_bytes = unpad(cipher.decrypt(encrypted_message), AES.block_size)
    return decrypted_bytes.decode('utf-8')
