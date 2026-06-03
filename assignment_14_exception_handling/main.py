# =========================================================
# Assignment-14: Exception Handling in Python
# =========================================================


import logging

logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(message)s"
)


# 1. Simple Exception
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")


# 2. Multiple Except
try:
    n = int(input("Enter number: "))
    print(100 / n)
except ZeroDivisionError:
    print("Zero error")
except ValueError:
    print("Invalid input")


# 3. Raise Exception
def check_age(age):
    if age < 18:
        raise Exception("Age must be 18+")
    print("Allowed")

try:
    check_age(15)
except Exception as e:
    print(e)


# 4. Custom Exception
class BalanceError(Exception):
    pass

class Bank:
    def __init__(self, bal):
        self.bal = bal

    def withdraw(self, amt):
        if amt > self.bal:
            raise BalanceError("Insufficient Balance")
        self.bal -= amt

try:
    b = Bank(1000)
    b.withdraw(1500)
except BalanceError as e:
    print(e)


# 5. finally block
try:
    f = open("file.txt", "r")
except:
    print("File error")
finally:
    print("Always executed")


# 6. Common Errors

# FileNotFoundError
try:
    open("no.txt")
except FileNotFoundError:
    print("File not found")

# TypeError
try:
    print("Hi" + 10)
except TypeError:
    print("Type error")

# IndexError
try:
    a = [1,2,3]
    print(a[5])
except IndexError:
    print("Index error")

# AttributeError
class A:
    pass

try:
    obj = A()
    print(obj.x)
except AttributeError:
    print("Attribute error")


# 7. else block
try:
    x = int(input("Enter: "))
    print(100/x)
except:
    print("Error")
else:
    print("No error")


# 8. Logging error
try:
    print(10/0)
except ZeroDivisionError:
    logging.error("Division by zero")
    print("Logged error")


# 9. Input validation loop
while True:
    try:
        num = int(input("Enter integer: "))
        print("Valid:", num)
        break
    except ValueError:
        print("Try again")