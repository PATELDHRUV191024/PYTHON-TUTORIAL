#  Conditional Expressions in Python
A conditional expression in Python is used to make decisions based on a condition. It executes different blocks of code depending on whether a condition is True or False.



### 1. Types of Conditional Statements
Python has three main conditional statements:
1. if statement
2. if-else statement
3. if-elif-else statement


## If Statement  :
Definition: The if statement executes a block of code only when the given condition is True.

## Syntax:
if condition:
    statement


## If-Else Statement
Definition: The if-else statement executes one block when the condition is True and another block when the condition is False.

## Syntax:
if condition:
    statement1
else:
    statement2

## If-Elif-Else Statement
Definition: The if-elif-else statement is used to check multiple conditions.

## Syntax:
if condition1:
    statement1
elif condition2:
    statement2
elif condition3:
    statement3
else:
    statement4



### **Types of Conditional Statements in Python**

| No. | Statement          | Definition / Purpose                                             |
| --- | ------------------ | ---------------------------------------------------------------- |
| 1   | `if`               | Checks one condition and executes code if the condition is True. |
| 2   | `if-else`          | Checks one condition and executes one of two possible blocks.    |
| 3   | `if-elif-else`     | Checks multiple conditions and executes the matching block.      |
| 4   | Nested `if`        | Checks a condition inside another `if` statement.                |
| 5   | Ternary Expression | Writes a conditional statement in a single line.                 |




###  Relational Operators in Python
Definition: Relational operators are used to compare two values. They return a Boolean result: True or False.


### **Types of Relational Operators in Python**

| No. | Operator | Name                     | Example    | Output |
| --- | -------- | ------------------------ | ---------- | ------ |
| 1   | `==`     | Equal to                 | `10 == 10` | True   |
| 2   | `!=`     | Not equal to             | `10 != 5`  | True   |
| 3   | `>`      | Greater than             | `10 > 5`   | True   |
| 4   | `<`      | Less than                | `5 < 10`   | True   |
| 5   | `>=`     | Greater than or equal to | `10 >= 10` | True   |
| 6   | `<=`     | Less than or equal to    | `5 <= 10`  | True   |





## Logical Operators in Python
Definition: Logical operators are used to combine two or more conditions. They return a Boolean result (True or False).


## **1. Types of Logical Operators in Python**

| No. | Operator | Name        | Description                                     | Example              |
| --- | -------- | ----------- | ----------------------------------------------- | -------------------- |
| 1   | `and`    | Logical AND | Returns True if both conditions are True.       | `10 > 5 and 20 > 10` |
| 2   | `or`     | Logical OR  | Returns True if at least one condition is True. | `10 > 5 or 20 < 10`  |
| 3   | `not`    | Logical NOT | Reverses the result of a condition.             | `not(10 > 5)`        |

## **2. Truth Table of Logical Operators**

### **AND Operator**

| No. | Condition 1 | Condition 2 | Output |
| --- | ----------- | ----------- | ------ |
| 1   | True        | True        | True   |
| 2   | True        | False       | False  |
| 3   | False       | True        | False  |
| 4   | False       | False       | False  |

### **OR Operator**

| No. | Condition 1 | Condition 2 | Output |
| --- | ----------- | ----------- | ------ |
| 1   | True        | True        | True   |
| 2   | True        | False       | True   |
| 3   | False       | True        | True   |
| 4   | False       | False       | False  |

### **NOT Operator**

| No. | Condition | Output |
| --- | --------- | ------ |
| 1   | True      | False  |
| 2   | False     | True   |




### Elif Clause in Python
1. Definition
The elif clause in Python stands for Else If. It is used to check multiple conditions in a program.

When the if condition is False, Python checks the elif conditions one by one. If a condition is True, its corresponding block executes.


## Syntax

if condition1:
    statement1

elif condition2:
    statement2

elif condition3:
    statement3

else:
    statement4

