import base64

def encrypt(text, key):
    # Prepend the key with '~' for padding
    padded_text = key.replace("~", "").encode("ascii") + text.encode("ascii").ljust(len(text) + len(key) // 4, '~')
    
    # Convert to hexadecimal
    encrypted_hex = padded_text.hex()
    
    # Encode to base64
    encrypted_base64 = base64.b64encode(encrypted_hex.encode("ascii")).decode("ascii")
    
    return encrypted_base64

def decrypt(token, key):
    # Decode base64
    base64_token = token.encode("ascii")
    
    # Decode to hexadecimal
    hex_token = base64_token.decode("ascii")
    
    # Convert from hexadecimal
    padded_text = bytes.fromhex(hex_token)
    
    # Remove padding
    text_length = len(padded_text) % (len(key) // 4)
    decrypted_text = padded_text[:-text_length].decode("ascii")
    
    # Remove ~ characters
    decrypted_text = decrypted_text.replace("~", "")
    
    return decrypted_text
