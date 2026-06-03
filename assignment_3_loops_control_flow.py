# Assignment - 3 : Loops & Control Flow

# 1
print("1")

for i in range(10):
    print("Bright IT Career")


# 2
print("\n2")

i = 1

while i <= 20:
    print(i)
    i = i + 1


# 3
print("\n3")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == b:
    print("Equal")
else:
    print("Not Equal")


# 4
print("\n4")

for i in range(1, 51):

    if i % 2 == 0:
        print(i, "Even")
    else:
        print(i, "Odd")


# 5
print("\n5")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("Largest =", a)

elif b > c:
    print("Largest =", b)

else:
    print("Largest =", c)


# 6
print("\n6")

i = 10

while i <= 20:

    if i % 2 == 0:
        print(i)

    i = i + 1


# 7 Armstrong Number
print("\n7")

n = int(input("Enter number: "))

t = n
count = 0

while t > 0:
    count = count + 1
    t = t // 10

t = n
total = 0

while t > 0:
    d = t % 10
    total = total + (d ** count)
    t = t // 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")


# 8 Prime Number
print("\n8")

n = int(input("Enter number: "))

flag = 0

for i in range(2, n):

    if n % i == 0:
        flag = 1
        break

if n > 1 and flag == 0:
    print("Prime Number")
else:
    print("Not Prime Number")


# 9 Palindrome
print("\n9")

n = int(input("Enter number: "))

temp = n
rev = 0

while temp > 0:
    d = temp % 10
    rev = rev * 10 + d
    temp = temp // 10

if rev == n:
    print("Palindrome")
else:
    print("Not Palindrome")


# 10 Even or Odd
print("\n10")

n = int(input("Enter number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# 11 Gender
print("\n11")

g = input("Enter M or F: ")

if g == "M" or g == "m":
    print("Male")

elif g == "F" or g == "f":
    print("Female")

else:
    print("Invalid Input")


# 12 Multiplication Table
print("\n12")

n = int(input("Enter number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# 13 Count Digits
print("\n13")

n = int(input("Enter number: "))

count = 0

while n > 0:
    count = count + 1
    n = n // 10

print("Digits =", count)