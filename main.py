import random
import string

print("=== Password Generator ===")

# Password length
while True:
    try:
        length = int(input("Enter password length (6-10): "))

        if 6 <= length <= 10:
            break
        else:
            print("Password length must be between 6 and 10.")

    except ValueError:
        print("Please enter a valid number.")

# User choices
use_uppercase = input("Do you want to use uppercase letters? (y/n): ").lower()
use_digits = input("Do you want to use digits? (y/n): ").lower()
use_symbols = input("Do you want to use symbols? (y/n): ").lower()

# Character pool
characters = string.ascii_lowercase

if use_uppercase == "y":
    characters += string.ascii_uppercase

if use_digits == "y":
    characters += string.digits

if use_symbols == "y":
    characters += string.punctuation

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)