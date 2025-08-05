import random
import string

def password_create():
    alphabet = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    characters = alphabet + numbers + symbols

    length = int(input("With How many characters you wanna create a password:"))

    password =""
    for i in range(length):
        choosen_character = random.choice(characters)
        password += choosen_character

    print(f" Your password has been created: {password}")


print("Welcome to password creater")
start = input("if you want to create a password press y:")
if start == "y":
    password_create()

while True:
    again = input("Do you want to create another password? (y/n):")
    if again != "y":
        break
    password_create()
print("Thanks for choosing me")

