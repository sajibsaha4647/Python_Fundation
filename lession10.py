# ==========Lesson 10: OOP, object-oriented programming
from abc import ABC,abstractmethod 
import json

# ===== 1. Class and object =====
class Student:
    school = "new high school"

    def __init__(self,name,age):
        self.name = name
        self.age=age

    def introduce(self):
        return f"Hi i'm {self.name} , {self.age} years old from {self.school}"

s1 = Student("Imran", 25)
s2 = Student("Rahim", 22)
print(s1.introduce())
print(s2.introduce())


# ===== 2. Encapsulation (hiding data) =====

class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        
        self.__balance += amount

    def withdraw(self, amount):
        if amount> self.__balance:
            print("Insufficient funds !")
            return
        self.__balance -= amount

    @property
    def balance(self):
        return self.__balance

acc = BankAccount("Imran",100)
acc.deposit(500)
acc.withdraw(2000)

print("Balance:",acc.balance)


# ===== 3. Inheritance =====

class Animal:
    def __init__(self,name):
        self.name = name

    def speak(self):
        return "Some sound"
    
    def info(self):
        return f"{self.name} says {self.speak()}"

class Dog(Animal):

    # method overriding
    def speak(self):
        return "woof!"

class Cat(Animal):
    def __init__(self, name,color):
        super().__init__(name) # call the parent's constructor
        self.color = color
    
    def speak(self):
        return "Meow!"

d = Dog("Buddy")
c = Cat("Kitty","white")
print(d.info())
print(c.info(),"| color:",c.color)
print(isinstance(d,Animal))

# ===== 4. Polymorphism (same method, different behavior) =====
for animal in [Dog("Rex"),Cat("Tom","Black"),Animal("Generic")]:
    print(animal.info())

# ===== 5. Abstraction =====
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,r):
        self.r = r

    def area(self):
        return round(3.1416*self.r**2,2)

class Ractangle(Shape):
    def __init__(self,w,h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h


shapes = [Circle(5),Ractangle(4,6)]

for sh in shapes:
    print(type(sh).__name__, "area:", sh.area())

# ===== 6. Class method, static method and magic methods =====

class Point:
    count = 0
    def __init__(self,x,y):
       self.x ,self.y  = x,y
       Point.count += 1

# another way to create an object
    @classmethod
    def origin(cls):
        return cls(0,0)

    @staticmethod
    def distance(p1,p2):
        print(p1)
        print(p2)
        return ((p1.x-p2.x)**2 + (p1.y-p2.y)**2)**0.5

    def __str__(self):  # used by print()
        return f"Point({self.x}, {self.y})"

    def __add__(self, other): # write p1 + p2
        return Point(self.x+other.x, self.y + other.y)

    def __eq__(self, value):
        return self.x == value.x and self.y == value.y


p1 = Point(3,4)
p2 = Point.origin()
print(p1,p2)
print("Distance:", Point.distance(p1, p2))

# ---------- EXERCISE ----------
# Build a small Library system:
# - Book class (title, author, is_borrowed)
# - Library class with add_book, borrow_book, return_book and show_books

FILE = "students.json"

def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileExistsError:
        return {}


def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)