# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 2: Functions
# =============================================================================

# =============================================================================
# 1. BASIC FUNCTIONS
# =============================================================================

# Java:
# public static int add(int a, int b) {
#     return a + b;
# }

# Python: no access modifiers, no return type declaration, uses 'def'
def add(a, b):
    return a + b

result = add(3, 4)
print(result)    # 7


# =============================================================================
# 2. DEFAULT PARAMETERS
# =============================================================================

# Java requires method overloading for defaults:
# public static void greet(String name) { greet(name, "Hello"); }
# public static void greet(String name, String greeting) { ... }

# Python supports default values directly:
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Hello, Alice!
greet("Bob", "Hi")          # Hi, Bob!


# =============================================================================
# 3. KEYWORD ARGUMENTS
# =============================================================================

# Python allows calling functions with named arguments (order doesn't matter)
def create_profile(name, age, city="Unknown"):
    return f"Name: {name}, Age: {age}, City: {city}"

# Positional (like Java)
print(create_profile("Alice", 30, "NYC"))

# Keyword (Python-only - very readable!)
print(create_profile(age=25, name="Bob", city="LA"))
print(create_profile("Charlie", city="Chicago", age=35))


# =============================================================================
# 4. RETURNING MULTIPLE VALUES
# =============================================================================

# Java: return only one value (use arrays, lists, or wrapper objects)
# Python: return multiple values as a tuple (unpacked automatically)

def min_max(numbers):
    return min(numbers), max(numbers)   # returns a tuple

minimum, maximum = min_max([3, 1, 4, 1, 5, 9, 2, 6])
print(f"Min: {minimum}, Max: {maximum}")


# =============================================================================
# 5. *args - VARIABLE POSITIONAL ARGUMENTS
# =============================================================================

# Java: varargs  public static int sum(int... nums) { ... }
# Python: *args (the * unpacks)

def sum_all(*args):            # args is a tuple of all passed values
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3))        # 6
print(sum_all(1, 2, 3, 4, 5))  # 15


# =============================================================================
# 6. **kwargs - VARIABLE KEYWORD ARGUMENTS
# =============================================================================

# No Java equivalent - passes named arguments as a dictionary

def print_info(**kwargs):      # kwargs is a dict
    for key, value in kwargs.items():
        print(f"  {key} = {value}")

print_info(name="Alice", age=30, city="NYC")
# name = Alice
# age = 30
# city = NYC


# =============================================================================
# 7. FUNCTIONS AS FIRST-CLASS OBJECTS (Python differentiator)
# =============================================================================

# In Java, you need Functional Interfaces (Java 8+) or anonymous classes
# In Python, functions are objects - pass them around freely

def square(x):
    return x * x

def apply(func, value):        # func is a function passed as argument
    return func(value)

print(apply(square, 5))        # 25

# Assign function to a variable
my_func = square
print(my_func(4))              # 16


# =============================================================================
# 8. LAMBDA FUNCTIONS (Anonymous Functions)
# =============================================================================

# Java: (x) -> x * x   (lambda expression in Java 8+)
# Python: lambda x: x * x

square_lambda = lambda x: x * x
print(square_lambda(6))        # 36

# Common use: sorting with custom key
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
students.sort(key=lambda student: student[1])  # sort by grade
print(students)  # [('Charlie', 78), ('Alice', 85), ('Bob', 92)]

# Same with built-in sorted()
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print(sorted_students)


# =============================================================================
# 9. NESTED FUNCTIONS & CLOSURES
# =============================================================================

def outer(x):
    def inner(y):              # inner function has access to outer's x
        return x + y           # closure over x
    return inner               # return the function itself!

add_5 = outer(5)              # add_5 is now a function
print(add_5(3))               # 8
print(add_5(10))              # 15


# =============================================================================
# 10. DOCSTRINGS (Python's Javadoc equivalent)
# =============================================================================

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Args:
        length (float): The length of the rectangle.
        width (float): The width of the rectangle.

    Returns:
        float: The area of the rectangle.
    """
    return length * width

# Access docstring programmatically
print(calculate_area.__doc__)

# Usage
area = calculate_area(5.0, 3.0)
print(f"Area: {area}")
