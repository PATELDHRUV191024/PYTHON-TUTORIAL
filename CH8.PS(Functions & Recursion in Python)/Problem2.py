## Convert Celsius to Fahrenheit using a function

## Formula: (F = (C \times 9/5) + 32\)

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


c = 37
f = celsius_to_fahrenheit(c)

print("Fahrenheit:", f)