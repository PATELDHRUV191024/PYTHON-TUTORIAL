## Find the greatest of three numbers using a function

def greatest(a, b, c):
    if a > b and a > c:
        print(a, "is the greatest number")
    elif b > a and b > c:
        print(b, "is the greatest number")
    else:
        print(c, "is the greatest number")


greatest(10, 25, 15)