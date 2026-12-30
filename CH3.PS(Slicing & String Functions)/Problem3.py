#Python Program to Detect Double Spaces in a String

# Detect double spaces in a string

name = "Hello  Dhruv"

if "  " in name:
    print("Double spaces detected")
else:
    print("No double spaces detected")

 #Find the position of double spaces

text = "Hello  Python"

position = text.find("  ")

print("Position of double space:", position)