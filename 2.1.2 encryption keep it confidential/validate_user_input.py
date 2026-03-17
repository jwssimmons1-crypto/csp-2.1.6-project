# validate_user_input.py

def get_valid_int(prompt):
    temp = input(prompt)
    while not temp.isdigit():
        print("Invalid input. Please enter a whole number.")
        temp = input(prompt)
    return int(temp)# 

# isalpha() is a string method that checks if all characters in a string are alphabetic and returns True if they are, and False otherwise.