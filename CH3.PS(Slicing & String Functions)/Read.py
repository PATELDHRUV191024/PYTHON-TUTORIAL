# read.py - Python String Functions

# Read input from user
name = input("Enter your name: ")

print("\n--- String Functions ---")

# Display original string
print("Original String:", name)

# Uppercase
print("Uppercase:", name.upper())

# Lowercase
print("Lowercase:", name.lower())

# Capitalize
print("Capitalize:", name.capitalize())

# Title
print("Title:", name.title())

# Length
print("Length:", len(name))

# Reverse
print("Reverse:", name[::-1])

# Count characters
print("Count of 'a':", name.lower().count("a"))

# Replace
print("Replace:", name.replace("a", "@"))

# Remove spaces
print("Strip:", name.strip())

# Check alphabet
print("Is Alphabet:", name.isalpha())

# Check alphanumeric
print("Is Alphanumeric:", name.isalnum())