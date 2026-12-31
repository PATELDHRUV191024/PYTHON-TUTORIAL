#  Dictionary Methods Examples

student = {
    "name": "Dhruv",
    "age": 21,
    "course": "B.Tech"
}

print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))

student.update({"age": 22})
print(student)

student.pop("course")
print(student)





#   Set Methods Examples

s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}

print("Union:", s1.union(s2))

print("Intersection:", s1.intersection(s2))

print("Difference:", s1.difference(s2))

print("Symmetric Difference:", s1.symmetric_difference(s2))

s1.add(70)
print("After adding:", s1)

s1.remove(20)
print("After removing:", s1)




