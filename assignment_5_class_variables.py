# Assignment 5 - Class Variables

# 1 Class Variable Access Using Class

class Office:
    name = "Bright IT"

print("1")
print(Office.name)


# 2 Access Using Object

obj = Office()

print("\n2")
print(obj.name)


# 3 Change Through Object

obj1 = Office()
obj1.name = "Tech World"

print("\n3")
print(obj1.name)
print(Office.name)


# 4 Change Through Class

Office.name = "Global IT"

obj2 = Office()
obj3 = Office()

print("\n4")
print(Office.name)
print(obj2.name)
print(obj3.name)


# 5 Class Variable and Instance Variable

class Worker:

    company = "ABC"

    def __init__(self, n):
        self.emp_name = n

w1 = Worker("Ravi")
w2 = Worker("Sita")

print("\n5")
print(w1.company)
print(w2.company)

print(w1.emp_name)
print(w2.emp_name)


# 6 Counter Program

class Student:

    total = 0

    def __init__(self):
        Student.total += 1

s1 = Student()
s2 = Student()
s3 = Student()

print("\n6")
print(Student.total)


# 7 Configuration Example

class Training:

    course = "Python"

t1 = Training()
t2 = Training()

print("\n7")
print(t1.course)
print(t2.course)

Training.course = "Java"

print(t1.course)
print(t2.course)