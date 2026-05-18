import random
import string

def generate_password(length):
    charecters = string.ascii_letters + string.digits +string.punctuation
    

    password=""

    for _ in range (length):
        password += random.choice(charecters)

    return password
    
length = int (input ("Enter password length : "))
password =generate_password(length)

print("\nGenerated password: ")
print(password)
