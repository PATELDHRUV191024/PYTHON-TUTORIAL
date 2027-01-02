## What is a Loop in Python?
A loop in Python is used to execute a block of code repeatedly until a given condition is satisfied.

Loops help us avoid writing the same code multiple times.

## Types of Loops in Python
1. for loop
2. while loop

## Loop control statements:
- break
- continue
- pass


## For Loop in Python
Definition: A for loop is used to iterate over a sequence such as a list, tuple, string, or range.

## Syntax

for variable in sequence:
    statement


## While Loop in Python
Definition: A while loop executes a block of code repeatedly as long as the given condition is True.

## Syntax

while condition:
    statement


## Break Statement in Python
Definition: The break statement is used to immediately stop or terminate a loop, even if the condition is still True.

# Ex:-
for i in range(1, 11):

    if i == 5:
        break

    print(i)


## Continue Statement in Python
Definition: The continue statement skips the current iteration and moves to the next iteration of the loop.

# Ex:-
for i in range(1, 11):

    if i == 5:
        continue

    print(i)
    

