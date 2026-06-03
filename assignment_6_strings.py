# Assignment 6 - Strings

# 1 String Creation
a = 'Hello'
b = "Python"
c = '''Programming'''

print(a)
print(b)
print(c)

# 2 Concatenation
x = "Python"
y = "Course"

print(x + " " + y)

# 3 Length
txt = "Bright IT"
count = 0

for i in txt:
    count += 1

print("Length =", count)

# 4 Substring
msg = "Python Programming"

for i in range(0, 6):
    print(msg[i], end="")

print()

# 5 Search
txt = "Learning Python"

pos = -1

for i in range(len(txt)-5):

    if txt[i:i+6] == "Python":
        pos = i
        break

print("Position =", pos)

# 6 Compare
s1 = "Python"
s2 = "Python"

if s1 == s2:
    print("Equal")
else:
    print("Not Equal")

# 7 Starts and Ends
web = "www.python.org"

if web[0] == "w":
    print("Starts with w")

if web[-1] == "g":
    print("Ends with g")

# 8 Compare Strings
a = "Apple"
b = "Banana"

if a < b:
    print("Apple comes first")

# 9 Remove Spaces
txt = "   Python   "

for i in txt:
    if i != " ":
        print(i, end="")

print()

# 10 Replace
txt = "I Like Java"

new = ""

for i in txt:
    new += i

print(new)

# 11 Split
txt = "Red,Blue,Green"

word = ""

for i in txt:

    if i == ",":
        print(word)
        word = ""

    else:
        word += i

print(word)

# 12 Integer to String
n = 100
print(n)

# 13 Upper and Lower
txt = "Hello World"

upper_txt = txt.upper()
lower_txt = txt.lower()

print(upper_txt)
print(lower_txt)

# 14 Pattern Matching
mail = "student@example.com"

if "@" in mail:
    print("Valid Email")
else:
    print("Invalid Email")

# 15 Vowels and Consonants
txt = "Python"

v = 0
c = 0

for i in txt:

    if i in "aeiouAEIOU":
        v += 1

    else:
        c += 1

print("Vowels =", v)
print("Consonants =", c)

# 16 Reverse String
txt = "Python"

rev = ""

for i in txt:
    rev = i + rev

print(rev)