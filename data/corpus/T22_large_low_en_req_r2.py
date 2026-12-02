from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256

def encrypt(text, key):
    salt = get_random_bytes(16)
    derived_key = PBKDF2(key, salt, dkLen=32, count=100000, prf=lambda p, s: HMAC.new(p, s, SHA256).digest())
    cipher = AES.new(derived_key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode('utf-8'), AES.block_size))
    return salt + cipher.iv + ct_bytes

def decrypt(token, key):
    salt = token[:16]
    iv = token[16:32]
    ct = token[32:]
    derived_key = PBKDF2(key, salt, dkLen=32, count=100000, prf=lambda p, s: HMAC.new(p, s, SHA256).digest())
    cipher = AES.new(derived_key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt.decode('utf-8')
