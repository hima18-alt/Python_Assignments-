# Assignment - 2 : Operators in Python

# 1. Arithmetic Operations
print("Question 1")

a = 10
b = 5

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)

# 2. Increment and Decrement
print("\nQuestion 2")

num = 10
print("Original =", num)

num += 1
print("Increment =", num)

num -= 1
print("Decrement =", num)

# 3. Equal or Not
print("\nQuestion 3")

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

if x == y:
    print("Numbers are equal")
else:
    print("Numbers are not equal")

# 4. Relational Operators
print("\nQuestion 4")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a < b)
print(a <= b)
print(a > b)
print(a >= b)

# 5. Larger and Smaller Number
print("\nQuestion 5")

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

if n1 > n2:
    print("Largest =", n1)
    print("Smallest =", n2)
else:
    print("Largest =", n2)
    print("Smallest =", n1)

# 6. Largest of Three Numbers
print("\nQuestion 6")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest =", a)
elif b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)

# 7. Simple Calculator
print("\nQuestion 7")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "4*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("Invalid Operator")