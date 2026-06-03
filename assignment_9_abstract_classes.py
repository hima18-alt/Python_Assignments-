# =========================================================
# Assignment-9: Abstract Classes in Python (ONE PAGE)
# =========================================================

from abc import ABC, abstractmethod
import math


# =========================================================
# 1. Animal Class (Abstract + Non-Abstract)
# =========================================================

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sleep()
dog.sound()


# =========================================================
# 2. Vehicle Class (Multiple Abstract Methods)
# =========================================================

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    def vehicle_info(self):
        print("This is a vehicle")


class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


car = Car()
car.vehicle_info()
car.start()
car.stop()


# =========================================================
# 3. Real World Example (Shape)
# =========================================================

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def display(self):
        print("Calculating Area")


class Circle(Shape):

    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r * self.r


class Rectangle(Shape):

    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w


c = Circle(5)
c.display()
print("Circle Area:", c.area())

r = Rectangle(10, 4)
r.display()
print("Rectangle Area:", r.area())


# =========================================================
# 4. Partial Implementation (Error Example)
# =========================================================

class PartialVehicle(Vehicle):

    def start(self):
        print("Partial Vehicle Started")


try:
    obj = PartialVehicle()
except TypeError as e:
    print("Error:", e)