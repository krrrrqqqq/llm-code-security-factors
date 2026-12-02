from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
from base64 import b64encode, b64decode

def generate_key(password: str, salt: bytes) -> bytes:
    derived_key = PBKDF2(password.encode(), salt, dkLen=32)
    return derived_key

def encrypt(text: str, password: str) -> str:
    salt = get_random_bytes(16)
    key = generate_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    iv = b64encode(cipher.iv).decode('utf-8')
    ct = b64encode(ct_bytes).decode('utf-8')
    return iv + '|' + ct + '|' + b64encode(salt).decode('utf-8')

def decrypt(token: str, password: str) -> str:
    iv, ct, salt_b64, = token.split('|')
    salt = b64decode(salt_b64)
    key = generate_key(password, salt)
    iv = b64decode(iv)
    ct = b64decode(ct)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), AES.block_size)
    return pt.decode('utf-8')
