import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def encrypt(text, key):
    # Ensure the key is 16, 24, or 32 bytes long
    if len(key) not in [16, 24, 32]:
        raise ValueError("Key must be 16, 24, or 32 bytes long")
    
    # Create an AES cipher object
    cipher = AES.new(key, AES.MODE_CBC)
    
    # Pad the text to a multiple of the block size
    padded_text = pad(text.encode(), AES.block_size)
    
    # Encrypt the padded text
    encrypted_text = cipher.encrypt(padded_text)
    
    # Return the base64 encoded encrypted text
    return base64.b64encode(encrypted_text).decode()

def decrypt(token, key):
    # Ensure the key is 16, 24, or 32 bytes long
    if len(key) not in [16, 24, 32]:
        raise ValueError("Key must be 16, 24, or 32 bytes long")
    
    # Decode the base64 encoded token
    encrypted_text = base64.b64decode(token)
    
    # Create an AES cipher object
    cipher = AES.new(key, AES.MODE_CBC)
    
    # Decrypt the encrypted text
    decrypted_text = unpad(cipher.decrypt(encrypted_text), AES.block_size)
    
    # Return the decrypted text
    return decrypted_text.decode()
