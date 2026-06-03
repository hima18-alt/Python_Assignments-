# 1. Simple Class
print("1 Simple Class")

class Stu:
    def set(self, n, a):
        self.n = n
        self.a = a

    def show(self):
        print(self.n)
        print(self.a)

s = Stu()
s.set("John", 21)
s.show()

print("\n-----\n")


# 2. Validation
print("2 Validation")

class Stu2:
    def set(self, n, a):
        self.n = n

        if a > 0:
            self.a = a
        else:
            print("Wrong age")
            self.a = 0

    def show(self):
        print(self.n)
        print(self.a)

s2 = Stu2()
s2.set("Emma", -5)
s2.show()

print("\n-----\n")


# 3. Getter Setter (manual style)
print("3 Getter Setter")

class Stu3:
    def __init__(self, n, a):
        self.n = n
        self._a = 0
        self.set_age(a)

    def set_age(self, a):
        if a > 0:
            self._a = a
        else:
            print("Wrong age")

    def get_age(self):
        return self._a

st = Stu3("Sophia", 22)
print(st.get_age())

st.set_age(-10)
print(st.get_age())

print("\n-----\n")


# 4. Read Only
print("4 Read Only")

class Emp:
    def __init__(self, i):
        self._id = i

    def get_id(self):
        return self._id

e = Emp(101)
print(e.get_id())

print("\n-----\n")


# 5. Bank System
print("5 Bank")

class Bank:
    def __init__(self, n, b):
        self.n = n
        self.b = b

    def dep(self, amt):
        if amt > 0:
            self.b += amt
            print("Dep", amt)
        else:
            print("Wrong")

    def wit(self, amt):
        if amt <= 0:
            print("Wrong")
        elif amt > self.b:
            print("No balance")
        else:
            self.b -= amt
            print("Wit", amt)

    def bal(self):
        print("Bal", self.b)

b = Bank("Mike", 1000)
b.dep(500)
b.wit(300)
b.wit(2000)
b.bal()

print("\n-----\n")


# 6. Internal vars
print("6 Internal")

class Test:
    def __init__(self):
        self.pub = "Public"
        self._int = "Internal"

t = Test()
print(t.pub)
print(t._int)

print("\n-----\n")


# 7. Computed value
print("7 Area")

class Rect:
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

r = Rect(10, 5)
print(r.area())

print("\n-----\n")


# 8. Password check (manual)
print("8 Password")

class Pass:
    def __init__(self, p):
        self.p = p

    def check(self):
        digit = 0

        for i in self.p:
            if i >= '0' and i <= '9':
                digit = 1

        if len(self.p) >= 8 and digit == 1:
            print("Valid")
        else:
            print("Invalid")

p1 = Pass("Python123")
p1.check()

p2 = Pass("hello")
p2.check()