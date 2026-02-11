'''import secrets
import string

print("Random Password Generator")

length = int(input("Enter password length: "))

use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
use_digits = input("Include digits? (y/n): ").lower() == 'y'
use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

alphabet = ""
if use_lower:
    alphabet += string.ascii_lowercase
if use_upper:
    alphabet += string.ascii_uppercase
if use_digits:
    alphabet += string.digits
if use_symbols:
    alphabet += string.punctuation

if not alphabet:
    print("You must select at least one character type!")
else:
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    print("Generated Password:", password)'''

import secrets
import string
print("Random Password Generator")
Length = int(input("Enter the Length of the password: "))
lower = input("Include Lowercase Letters? (y/n): ").lower() == 'y'
upper = input("Include Uppercase Letters? (y/n): ").lower() == 'y'
digits = input("Include Digits? (y/n): ").lower() == 'y'
symbols = input("Include Symbols? (y/n): ").lower == 'y'

a = ""
if lower:
    a += string.ascii_lowercase
if upper:
    a += string.ascii_uppercase
if digits:
    a += string.digits
if symbols:
    a += string.punctuation
if not a:
    print("You must select at least one character type!")
else:
    password = ''.join(secrets.choice(a) for _ in range(Length))
    print("Generated Password:", password)