# Create an Empty Dictionary for 4 Friends

friends = {}

for i in range(4):
    name = input("Enter friend's name: ")
    language = input("Enter favourite language: ")

    friends[name] = language

print("\nFriends and their favourite languages:")
print(friends)