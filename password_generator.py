
import random
def pass_generat(): # genrates a random password

    password = ""

    for i in range(8):
        password = password + chr(random.randint(33, 126))
    return print(password)
     

pass_generat()

import re
def password_check(password): #password validation function
    if len(password) < 8:
        raise Exception("Password must be at least 8 characters long.")
    elif not re.search(r"[A-Z]", password):
        raise Exception("Password must contain at least one uppercase letter.")
    elif not re.search(r"[a-z]", password):
        raise Exception("Password must contain at least one lowercase letter.")
    elif not re.search(r"[0-9]", password):
        raise Exception("Password must contain at least one digit.")
    elif not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        raise Exception("Password must contain at least one special character.")
    return True


try:
    sifrem = input("Enter a password to validate: ") # Get password from user
    password_check(sifrem)
except Exception as e:
    print("Password validation failed:", e)
finally:
    print("Password validation completed.")