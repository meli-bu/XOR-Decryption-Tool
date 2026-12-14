
# ASTU Cryptography CTF
# XOR Decryption Tool

# Get the XOR key from the user
key_input = input("Enter XOR key: ").strip()

# Convert the key to an integer
key = int(key_input, 0)

# Validate the key
if not 0 <= key <= 255:
    raise ValueError("Key must be between 0 and 255.")

# Get encrypted ciphertext in hexadecimal
ciphertext_hex = input("Enter ciphertext (HEX): ").strip()

# Convert hexadecimal ciphertext into bytes
ciphertext = bytes.fromhex(ciphertext_hex)

# Decrypt using the XOR operation
plaintext = bytes(byte ^ key for byte in ciphertext)

# Convert bytes into readable text
message = plaintext.decode("utf-8", errors="replace")

# Display decrypted message
print("Decrypted message:", message)
