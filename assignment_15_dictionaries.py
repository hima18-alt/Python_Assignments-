# =========================================================
# Assignment-15: Dictionaries in Python
# =========================================================


# 1. Create Dictionary
students = {
    101: "Alice",
    102: "Bob",
    103: "Charlie"
}

print(students)


# 1.1 Add Values
students[104] = "David"
students[105] = "Emma"
print(students)


# 1.2 Update Value
students[103] = "Chris"
print(students)


# 1.3 Access Values
print(students[102])

for name in students.values():
    print(name)


# 1.4 Loop Dictionary
for sid, name in students.items():
    print(sid, name)


# 1.5 Keys Only
print(list(students.keys()))


# 1.6 Values Only
print(list(students.values()))


# 1.7 Nested Dictionary
details = {
    101: {"name": "Alice", "age": 21},
    102: {"name": "Bob", "age": 22}
}

print(details)


# 1.8 Nested Access
print(details[101]["name"])
print(details[101]["age"])


# 1.9 Delete Operations
temp = {101: "A", 102: "B", 103: "C"}

del temp[102]
print(temp)

temp.popitem()
print(temp)


# 2. Check Key
if 103 in students:
    print("Exists")


# 3. Length
print(len(students))


# 4. Merge Dictionaries
d1 = {1: "A", 2: "B"}
d2 = {3: "C", 4: "D"}

print(d1 | d2)


# 5. Dictionary Comprehension
squares = {x: x*x for x in range(1, 6)}
print(squares)


# 6. Reverse Dictionary
orig = {1: "A", 2: "B", 3: "C"}

rev = {v: k for k, v in orig.items()}
print(rev)