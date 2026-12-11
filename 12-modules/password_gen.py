import random
import string

def generate_password(length = 12):
    charachter = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation

    result = ""

    for i in range(length):
        result += random.choice(charachter)

    return result

length = int(input("Enter a length of the password: "))


try:    
    if length < 8:
        raise ValueError

except ValueError:
    print("It must be at least 8 symbol")

else:
    password = generate_password(length)

    valid = True

    if not any(i in string.ascii_uppercase for i in password):
        print("It must be at least 1 uppercase")
        valid = False

    if not any(i in string.ascii_lowercase for i in password):
        print("It must be at least 1 lowercase")
        valid = False

    if not any(i in string.digits for i in password):
        print("It must be at least 1 digit")
        valid = False

    if not any(i in string.punctuation for i in password):
        print("It must be at least 1 punctation")
        valid = False
        
    elif valid:
        print(f"Your password: {password}")
