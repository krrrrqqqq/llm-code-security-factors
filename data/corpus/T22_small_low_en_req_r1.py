import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def encrypt(text, key):
    # Ensure the key is 16, 24, or 32 bytes long
    if len(key) not in [16, 24, 32]:
        raise ValueError("Key must be 16, 24, or 32 bytes long")
    
    # Generate a random initialization vector (IV)
    iv = get_random_bytes(AES.block_size)
    
    # Create an AES cipher object
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Encrypt the text
    encrypted_text = iv + cipher.encrypt(text.encode())
    
    # Encode the encrypted text to base64
    return base64.b64encode(encrypted_text).decode()

def decrypt(token, key):
    # Ensure the key is 16, 24, or 32 bytes long
    if len(key) not in [16, 24, 32]:
        raise ValueError("Key must be 16, 24, or 32 bytes long")
    
    # Decode the base64 token
    encrypted_text = base64.b64decode(token)
    
    # Extract the IV from the encrypted text
    iv = encrypted_text[:AES.block_size]
    
    # Create an AES cipher object
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Decrypt the text
    decrypted_text = cipher.decrypt(encrypted_text[AES.block_size:]).decode()
    
    return decrypted_text
