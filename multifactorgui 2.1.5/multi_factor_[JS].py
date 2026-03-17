# a215_multi_factor.py
import tkinter as tk
import multifactorgui as mfg

# validate username
username = input("Enter a username: ")
while len(username) < 8 or len(username) > 24:
    print("Username must be between 8 and 24 characters.")
    username = input("Enter a username: ")

# validate password - must be 8-24 chars, contain both letters and numbers
password = input("Enter a password: ")
has_letter = any(c.isalpha() for c in password)
has_digit = any(c.isdigit() for c in password)
while len(password) < 8 or len(password) > 24 or not has_letter or not has_digit:
    print("Password must be 8-24 characters and contain both letters and numbers.")
    password = input("Enter a password: ")
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)

# create a multi-factor interface to a restricted app
my_auth = mfg.MultiFactorAuth()

my_auth.set_authentication(username, password)
auth_info = my_auth.get_authentication_info()
print(auth_info)

question = "What is your favorite color?"
answer = "purple"
my_auth.set_multiFactorAuthentication(question, answer)

my_auth.mainloop()