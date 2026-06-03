# =========================================================
# Assignment-12: Constructors in Python
# =========================================================

from abc import ABC


# =========================================================
# 1. Default and Parameterized Constructors
# =========================================================

class Student:

    def __init__(self, student_name="Unknown", student_age=0):
        self.student_name = student_name
        self.student_age = student_age

    def display(self):
        print(f"Name: {self.student_name}, Age: {self.student_age}")


s1 = Student()
s2 = Student("Ravi")
s3 = Student("Kiran", 21)

s1.display()
s2.display()
s3.display()


# =========================================================
# 2. Parent Constructor Calling (Inheritance)
# =========================================================

class Person:

    def __init__(self, father_name):
        self.father_name = father_name
        print("Parent Constructor Called")


class Child(Person):

    def __init__(self, father_name, child_name):

        super().__init__(father_name)

        self.child_name = child_name
        print("Child Constructor Called")

    def show(self):
        print("Father Name:", self.father_name)
        print("Child Name:", self.child_name)


c1 = Child("Ramesh", "Arjun")
c1.show()


# =========================================================
# 3. Access Levels Simulation
# =========================================================

class AccessDemo:

    def __init__(self):

        self.public_data = "Public Data"
        self._protected_data = "Protected Data"
        self.__private_data = "Private Data"

    def show_private(self):
        print("Private Data:", self.__private_data)


obj = AccessDemo()

print("Public:", obj.public_data)
print("Protected:", obj._protected_data)

obj.show_private()

print("Private (mangling):", obj._AccessDemo__private_data)


# =========================================================
# 4. Constructor Attributes Concept
# =========================================================

class Product:

    def __init__(self, item_name, item_price, item_qty):
        self.item_name = item_name
        self.item_price = item_price
        self.item_qty = item_qty


p = Product("Mobile", 20000, 3)

print(p.item_name, p.item_price, p.item_qty)
print(p.__dict__)


# =========================================================
# 5. __str__ Method
# =========================================================

class Book:

    def __init__(self, book_title, book_author):
        self.book_title = book_title
        self.book_author = book_author

    def __str__(self):
        return f"{self.book_title} by {self.book_author}"


b = Book("Python Guide", "Guido")
print(b)


# =========================================================
# 6. *args Constructor
# =========================================================

class NumberBox:

    def __init__(self, *values):
        self.values = values

    def show(self):
        print("Values:", self.values)


n = NumberBox(5, 10, 15, 20)
n.show()


# =========================================================
# 7. Real World Example
# =========================================================

class Employee:

    def __init__(self, emp_name, emp_id, emp_salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.emp_salary = emp_salary

    def show(self):
        print(self.emp_name, self.emp_id, self.emp_salary)
        print("-" * 20)


e1 = Employee("Sita", 201, 50000)
e2 = Employee("Geeta", 202, 60000)
e3 = Employee("Meena", 203, 70000)

e1.show()
e2.show()
e3.show()