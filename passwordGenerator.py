import random
import string

def generate_password(length=12, use_uppercase=True, use_lowercase=True, 
                     use_digits=True, use_symbols=True):
    """Generate a random password with specified criteria"""
    
    # Initialize as empty string FIRST
    characters = ""
    
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    
    # Make sure we have at least some characters to choose from
    if not characters:
        return "Error: Must select at least one character type!"
    
    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password

# Simple menu
print("=== Password Generator ===")
length = int(input("Password length (default 12): ") or 12)
use_symbols = input("Include symbols? (y/n, default y): ").lower() != 'n'

password = generate_password(length=length, use_symbols=use_symbols)
print(f"\nYour password: {password}")