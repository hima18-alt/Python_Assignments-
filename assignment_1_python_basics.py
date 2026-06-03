# Assignment 1


# 1. Print Your Name

print("1. Print Your Name")
print("My Name is Hima Sri")


# 2. Comments in Python

print("\n2. Comments in Python")

# This is a single line comment

"""
This is a multi line comment.
Comments are used to explain the code.
"""

print("Comments help programmers understand the code.")


# 3. Basic Data Types

print("\n3. Basic Data Types")

num = 10
decimal_num = 15.5
is_active = True
name = "Hima"

print(num, type(num))
print(decimal_num, type(decimal_num))
print(is_active, type(is_active))
print(name, type(name))


# 4. Local and Global Variables

print("\n4. Local and Global Variables")

company = "Google"     # Global Variable


def display():
    employee = "Ravi"  # Local Variable

    print("Global Variable :", company)
    print("Local Variable :", employee)


display()


# 5. Type Checking and Dynamic Typing

print("\n5. Type Checking and Dynamic Typing")

value = 100
print(value, type(value))

value = "Python"
print(value, type(value))

value = 20.5
print(value, type(value))

value = False
print(value, type(value))


# 6. User Input

print("\n6. User Input")


user_name = input("Enter your name: ")
user_age = input("Enter your age: ")

print("Hello", user_name)
print("You are", user_age, "years old")