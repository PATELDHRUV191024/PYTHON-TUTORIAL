# Import random module to generate random choices
import random

# Display the game title
print("===== Snake, Water, Gun Game =====")

# Computer randomly selects Snake, Water, or Gun
# -1 = Water, 0 = Gun, 1 = Snake
computer = random.choice([-1, 0, 1])

# Take input from the user
youstr = input("Enter your choice (s for Snake, w for Water, g for Gun): ")

# Create a dictionary to convert user choices into numbers
youDict = {
    "s": 1,    # s represents Snake
    "w": -1,   # w represents Water
    "g": 0     # g represents Gun
}

# Create a reverse dictionary to convert numbers into names
reverseDict = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

# Check whether the user's choice is valid
if youstr not in youDict:

    # Display an error message for invalid input
    print("Invalid choice! Please enter s, w, or g.")

else:

    # Convert the user's choice into a number
    you = youDict[youstr]

    # Display the user's choice
    print("You chose:", reverseDict[you])

    # Display the computer's choice
    print("Computer chose:", reverseDict[computer])

    # Check whether both choices are the same
    if computer == you:

        # Display draw message
        print("It's a Draw!")

    # Check whether the user wins
    elif (computer - you) == -1 or (computer - you) == 2:

        # Display user winning message
        print("You Win!")

    # If none of the above conditions are true, computer wins
    else:

        # Display computer winning message
        print("Computer Wins!")