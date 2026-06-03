# =========================================================
# Assignment-13: Functions & Flexible Arguments in Python
# =========================================================


# =========================================================
# 1. Function with Parameters
# =========================================================

def add(a, b):
    return a + b

print("Sum:", add(10, 20))


# =========================================================
# 2. Default Parameters
# =========================================================

def greet(name, msg="Hello"):
    print(msg, name)

greet("John")
greet("Emma", "Good Morning")


# =========================================================
# 3. Keyword Arguments
# =========================================================

def student(name, age, city):
    print(name, age, city)

student(name="Alice", age=21, city="NY")
student(city="London", name="David", age=25)


# =========================================================
# 4. *args (Variable Arguments)
# =========================================================

def total(*nums):
    return sum(nums)

print("Total:", total(10, 20, 30, 40))


# =========================================================
# 5. **kwargs (Keyword Variable Args)
# =========================================================

def info(**data):
    for k, v in data.items():
        print(k, v)

info(name="Sophia", age=22, course="Python")


# =========================================================
# 6. Flexible Function (Type Checking)
# =========================================================

def process(x):

    if type(x) == int or type(x) == float:
        print("Square:", x * x)

    elif type(x) == str:
        print("Upper:", x.upper())

    else:
        print("Invalid Type")

process(5)
process("python")


# =========================================================
# 7. Advanced Function
# =========================================================

def price(base=0, *items, discount=0, **extra):

    total = base + sum(items) + sum(extra.values()) - discount
    return total

print("Final Price:", price(1000, 200, 300, discount=150, tax=50, delivery=100))


# =========================================================
# 8. Lambda Functions
# =========================================================

add = lambda a, b: a + b
square = lambda x: x * x

print(add(10, 20))
print(square(5))


# =========================================================
# 9. Map Function
# =========================================================

nums = [1, 2, 3, 4, 5]
print(list(map(lambda x: x*x, nums)))


# =========================================================
# 10. Filter Function
# =========================================================

nums = [1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda x: x % 2 == 0, nums)))