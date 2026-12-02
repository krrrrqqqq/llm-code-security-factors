from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
from base64 import b64encode, b64decode

def encrypt(text, key):
    salt = get_random_bytes(16)
    derived_key = PBKDF2(key, salt, dkLen=32)
    cipher = AES.new(derived_key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode('utf-8'), AES.block_size))
    ct = b64encode(salt + cipher.iv + ct_bytes).decode('utf-8')
    return ct

def decrypt(token, key):
    ct = b64decode(token)
    salt = ct[:16]
    iv = ct[16:32]
    ct_bytes = ct[32:]
    derived_key = PBKDF2(key, salt, dkLen=32)
    cipher = AES.new(derived_key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct_bytes), AES.block_size).decode('utf-8')
    return pt
