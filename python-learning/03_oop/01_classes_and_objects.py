# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 4: OOP - Classes & Objects
# =============================================================================

# =============================================================================
# 1. BASIC CLASS
# =============================================================================

# Java:
# public class Person {
#     private String name;
#     private int age;
#
#     public Person(String name, int age) {
#         this.name = name;
#         this.age = age;
#     }
#
#     public String getName() { return name; }
#     public void setName(String name) { this.name = name; }
#     public String toString() { return "Person(" + name + ", " + age + ")"; }
# }

class Person:
    # __init__ is the constructor (like Java's constructor)
    # 'self' is like Java's 'this' - must be first parameter always
    def __init__(self, name, age):
        self.name = name          # public by default
        self.age = age

    # Instance method - 'self' is required
    def greet(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."

    # __str__ is like Java's toString()
    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

    # __repr__ is for developer-facing representation
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"


# Create objects
alice = Person("Alice", 30)     # Java: Person alice = new Person("Alice", 30);
bob = Person("Bob", 25)

print(alice.greet())            # Hi, I'm Alice and I'm 30 years old.
print(str(alice))               # Person(name=Alice, age=30)
print(alice.name)               # Alice (direct access - no getter needed)
alice.age = 31                  # direct modification (no setter needed)


# =============================================================================
# 2. CLASS VARIABLES vs INSTANCE VARIABLES
# =============================================================================

# Java: static fields = class variables; instance fields = instance variables

class BankAccount:
    bank_name = "Python National Bank"   # class variable (shared by all)
    interest_rate = 0.05                 # class variable

    def __init__(self, owner, balance=0):
        self.owner = owner               # instance variable (unique per object)
        self.balance = balance           # instance variable

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds!")
        self.balance -= amount

    def get_interest(self):
        return self.balance * BankAccount.interest_rate

account1 = BankAccount("Alice", 1000)
account2 = BankAccount("Bob", 500)

print(BankAccount.bank_name)          # Python National Bank  (class access)
print(account1.bank_name)             # Python National Bank  (instance access)

account1.deposit(500)
print(account1.balance)               # 1500
print(account1.get_interest())        # 75.0


# =============================================================================
# 3. ENCAPSULATION - Private / Protected (Python convention)
# =============================================================================

# Python doesn't have true private (like Java's private keyword)
# Convention: _ = protected, __ = name-mangled (pseudo-private)

class Employee:
    def __init__(self, name, salary):
        self.name = name             # public
        self._department = "IT"      # protected (convention: don't access from outside)
        self.__salary = salary       # pseudo-private (name mangled to _Employee__salary)

    # Property decorator = Java's getter (pythonic way)
    @property
    def salary(self):
        return self.__salary

    # Property setter = Java's setter
    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = value

emp = Employee("Alice", 75000)
print(emp.name)                      # Alice
print(emp.salary)                    # 75000  (calls the getter)
emp.salary = 80000                   # calls the setter
print(emp.salary)                    # 80000


# =============================================================================
# 4. INHERITANCE
# =============================================================================

# Java: public class Animal { ... }
#       public class Dog extends Animal { ... }

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def speak(self):
        return f"{self.name} makes a sound"

    def __str__(self):
        return f"{self.species} named {self.name}"


class Dog(Animal):                   # extends Animal
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Java: super(name, "Dog")
        self.breed = breed

    def speak(self):                  # method override
        return f"{self.name} barks: Woof!"

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"


class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, "Cat")
        self.indoor = indoor

    def speak(self):
        return f"{self.name} meows: Meow!"


dog = Dog("Rex", "Labrador")
cat = Cat("Whiskers")

print(dog.speak())           # Rex barks: Woof!
print(cat.speak())           # Whiskers meows: Meow!
print(dog.fetch("ball"))     # Rex fetches the ball!

# isinstance() - like Java's instanceof
print(isinstance(dog, Dog))    # True
print(isinstance(dog, Animal)) # True
print(isinstance(dog, Cat))    # False


# =============================================================================
# 5. ABSTRACT CLASSES
# =============================================================================

from abc import ABC, abstractmethod

# Java: public abstract class Shape { public abstract double area(); }

class Shape(ABC):                   # ABC = Abstract Base Class
    @abstractmethod
    def area(self):                 # abstract method
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):             # concrete method (like Java non-abstract method)
        return f"I am a {type(self).__name__} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


circle = Circle(5)
rect = Rectangle(4, 6)

print(circle.describe())      # I am a Circle with area 78.54
print(rect.describe())        # I am a Rectangle with area 24.00
print(rect.perimeter())       # 20


# =============================================================================
# 6. SPECIAL (DUNDER) METHODS - Python's operator overloading
# =============================================================================

# Java: implement Comparable, override equals/hashCode

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):      # overloads +  (Java: hard to do without framework)
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):     # overloads *
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):       # overloads ==  (Java: override equals())
        return self.x == other.x and self.y == other.y

    def __len__(self):             # overloads len()
        return 2

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"


v1 = Vector(1, 2)
v2 = Vector(3, 4)

print(v1 + v2)            # Vector(4, 6)
print(v1 * 3)             # Vector(3, 6)
print(v1 == Vector(1, 2)) # True
print(len(v1))            # 2
