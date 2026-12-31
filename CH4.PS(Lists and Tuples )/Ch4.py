#Tuple Operations

a = (10, 20, 30, 40, 50)
b = (60, 70)

print("Original Tuple:", a)

# Indexing
print("First Element:", a[0])

# Negative Indexing
print("Last Element:", a[-1])

# Slicing
print("Slicing:", a[1:4])

# Concatenation
print("Concatenation:", a + b)

# Repetition
print("Repetition:", a * 2)

# Membership
print("20 in tuple:", 20 in a)

# Length
print("Length:", len(a))

# Maximum
print("Maximum:", max(a))

# Minimum
print("Minimum:", min(a))

# Sum
print("Sum:", sum(a))

# Count
print("Count:", a.count(20))

# Index
print("Index:", a.index(30))

# Sorting
print("Sorted:", sorted(a))