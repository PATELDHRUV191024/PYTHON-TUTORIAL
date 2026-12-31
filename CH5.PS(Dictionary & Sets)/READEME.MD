#   Dictionary Methods
A dictionary stores data in key-value pairs.

### **Python Dictionary Methods Table**

| No. | Method         | Description                           | Example                                   |
| --- | -------------- | ------------------------------------- | ----------------------------------------- |
| 1   | `keys()`       | Returns all keys                      | `student.keys()`                          |
| 2   | `values()`     | Returns all values                    | `student.values()`                        |
| 3   | `items()`      | Returns key-value pairs               | `student.items()`                         |
| 4   | `get()`        | Returns value of a key                | `student.get("name")`                     |
| 5   | `update()`     | Updates dictionary                    | `student.update({"age": 22})`             |
| 6   | `pop()`        | Removes a specified key               | `student.pop("age")`                      |
| 7   | `popitem()`    | Removes the last inserted pair        | `student.popitem()`                       |
| 8   | `clear()`      | Removes all items                     | `student.clear()`                         |
| 9   | `copy()`       | Creates a shallow copy                | `student.copy()`                          |
| 10  | `setdefault()` | Returns value; inserts key if missing | `student.setdefault("city", "Ahmedabad")` |
| 11  | `fromkeys()`   | Creates dictionary from given keys    | `dict.fromkeys(["a", "b"], 0)`            |





#  Set Methods
A set stores multiple unique values. It does not allow duplicate elements.

### **Python Set Methods Table**

| No. | Method                   | Description                                 | Example                       |
| --- | ------------------------ | ------------------------------------------- | ----------------------------- |
| 1   | `add()`                  | Adds one element                            | `s.add(50)`                   |
| 2   | `update()`               | Adds multiple elements                      | `s.update([50, 60])`          |
| 3   | `remove()`               | Removes an element; error if missing        | `s.remove(20)`                |
| 4   | `discard()`              | Removes an element; no error if missing     | `s.discard(20)`               |
| 5   | `pop()`                  | Removes an arbitrary element                | `s.pop()`                     |
| 6   | `clear()`                | Removes all elements                        | `s.clear()`                   |
| 7   | `copy()`                 | Creates a shallow copy                      | `s.copy()`                    |
| 8   | `union()`                | Combines two sets                           | `s1.union(s2)`                |
| 9   | `intersection()`         | Returns common elements                     | `s1.intersection(s2)`         |
| 10  | `difference()`           | Returns elements in first set only          | `s1.difference(s2)`           |
| 11  | `symmetric_difference()` | Returns elements not common to both         | `s1.symmetric_difference(s2)` |
| 12  | `issubset()`             | Checks whether one set is a subset          | `s1.issubset(s2)`             |
| 13  | `issuperset()`           | Checks whether one set is a superset        | `s1.issuperset(s2)`           |
| 14  | `isdisjoint()`           | Checks whether sets have no common elements | `s1.isdisjoint(s2)`           |

