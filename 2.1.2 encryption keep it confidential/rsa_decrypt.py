# a212_rsa_decrypt.py
import rsa as rsa

# Validate encryption key
key = int(input("Enter the Decryption Key: "))
mod_value = int(input("Enter the Modulus Value: "))
encrypted_msg = int(input("Enter the Encrypted Message: "))

msg = encrypted_msg.split(",")
print(rsa.decrypt(key, mod_value, msg))