## **1. List – Definition**

A **List** in Python is a built-in data type used to store multiple items in a single variable. A list is ordered, mutable (changeable), and allows duplicate values. Lists are created using square brackets `[ ]`.

**Example:**

```python
fruits = ["Apple", "Banana", "Mango"]

print(fruits)
```

Output:

```plaintext
['Apple', 'Banana', 'Mango']
```

## **2. Tuple – Definition**

A **Tuple** in Python is a built-in data type used to store multiple items in a single variable. A tuple is ordered, immutable (unchangeable), and allows duplicate values. Tuples are created using parentheses `( )`.

**Example:**

```python
fruits = ("Apple", "Banana", "Mango")

print(fruits)
```

Output:

```plaintext
('Apple', 'Banana', 'Mango')
```

## **3. Difference Between List and Tuple**

| List                    | Tuple                    |
| ----------------------- | ------------------------ |
| Uses `[ ]` brackets     | Uses `( )` brackets      |
| Mutable (changeable)    | Immutable (unchangeable) |
| Allows duplicate values | Allows duplicate values  |
| Ordered collection      | Ordered collection       |
| Used for changing data  | Used for fixed data      |

Important for exams

**Remember:**

- List = Mutable (Changeable).
- Tuple = Immutable (Unchangeable).


### **List Methods in Python**

| No. | Method      | Description                            | Example              |
| --- | ----------- | -------------------------------------- | -------------------- |
| 1   | `append()`  | Adds an element at the end             | `a.append(60)`       |
| 2   | `extend()`  | Adds multiple elements                 | `a.extend([60, 70])` |
| 3   | `insert()`  | Adds an element at a specific position | `a.insert(1, 15)`    |
| 4   | `remove()`  | Removes a specific element             | `a.remove(20)`       |
| 5   | `pop()`     | Removes an element by index            | `a.pop(2)`           |
| 6   | `clear()`   | Removes all elements                   | `a.clear()`          |
| 7   | `index()`   | Returns the element position           | `a.index(30)`        |
| 8   | `count()`   | Counts occurrences                     | `a.count(20)`        |
| 9   | `sort()`    | Sorts elements                         | `a.sort()`           |
| 10  | `reverse()` | Reverses list order                    | `a.reverse()`        |
| 11  | `copy()`    | Creates a copy of the list             | `b = a.copy()`       |