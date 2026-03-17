#a212_rsa_encrypt.py
import rsa as rsa

# Validate encryption key
temp = input("Enter the Encryption Key: ")
while not temp.isdigit():
    print("Invalid input. Please enter a whole number.")
    temp = input("Enter the Encryption Key: ")
key = int(temp)

# Validate modulus
temp = input("Enter the Modulus: ")
while not temp.isdigit():
    print("Invalid input. Please enter a whole number.")
    temp = input("Enter the Modulus: ")
mod_value = int(temp)

plaintext = input("Enter a message to encrypt: ")
encrypted_msg = rsa.encrypt(key, mod_value, plaintext)
print("Encrypted Message:", encrypted_msg)
