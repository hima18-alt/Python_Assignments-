# Class A
class A:
    def __init__(self):
        self.v = "A value"
        print("A constructor")

    def m1(self):
        print("A method 1")

    def m2(self):
        print("A method 2")

    def show(self):
        print("A show")


# Class B
class B(A):
    def __init__(self):
        A.__init__(self)
        self.v = "B value"
        print("B constructor")

    def m3(self):
        print("B method 1")

    def m4(self):
        print("B method 2")

    def show(self):
        print("B show")
        A.show(self)


# Class C
class C(B):
    def __init__(self):
        B.__init__(self)
        self.v = "C value"
        print("C constructor")

    def m5(self):
        print("C method 1")

    def m6(self):
        print("C method 2")

    def show(self):
        print("C show")
        B.show(self)


print("\n===== OBJECT CREATION =====\n")

# A object
a = A()
a.m1()
a.m2()
a.show()

print("\n-----\n")

# B object
b = B()
b.m1()
b.m2()
b.m3()
b.m4()
b.show()

print("\n-----\n")

# C object
c = C()
c.m1()
c.m2()
c.m3()
c.m4()
c.m5()
c.m6()
c.show()

print("\n===== POLYMORPHISM =====\n")

x = B()
x.show()

x = C()
x.show()

print("\n===== VARIABLES =====\n")

print(a.v)
print(b.v)
print(c.v)

print("\n===== REFERENCE =====\n")

ref = C()
print(ref.v)


print("\n===== REAL WORLD =====\n")


class Vehicle:
    def start(self):
        print("Vehicle start")


class Car(Vehicle):
    def start(self):
        print("Car start")
        Vehicle.start(self)


class ElectricCar(Car):
    def start(self):
        print("Electric car silent start")
        Car.start(self)


ev = ElectricCar()
ev.start()