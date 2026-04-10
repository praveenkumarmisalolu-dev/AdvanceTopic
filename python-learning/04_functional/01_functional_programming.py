# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 6: Functional Programming
# =============================================================================
# Java has Streams API (Java 8+). Python has built-ins: map, filter, reduce
# Python also has comprehensions which are often preferred

# =============================================================================
# 1. MAP  (like Java's stream().map())
# =============================================================================

numbers = [1, 2, 3, 4, 5]

# Java: numbers.stream().map(n -> n * n).collect(Collectors.toList())
squares = list(map(lambda x: x ** 2, numbers))
print(squares)           # [1, 4, 9, 16, 25]

# Pythonic way: list comprehension (preferred)
squares_comp = [x ** 2 for x in numbers]
print(squares_comp)      # [1, 4, 9, 16, 25]

# map with a named function
def double(x):
    return x * 2

doubled = list(map(double, numbers))
print(doubled)           # [2, 4, 6, 8, 10]


# =============================================================================
# 2. FILTER  (like Java's stream().filter())
# =============================================================================

# Java: numbers.stream().filter(n -> n % 2 == 0).collect(Collectors.toList())
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)             # [2, 4]

# Pythonic way: list comprehension with condition
evens_comp = [x for x in numbers if x % 2 == 0]
print(evens_comp)        # [2, 4]


# =============================================================================
# 3. REDUCE  (like Java's stream().reduce())
# =============================================================================

from functools import reduce

# Java: numbers.stream().reduce(0, Integer::sum)
total = reduce(lambda acc, x: acc + x, numbers)
print(total)             # 15

product = reduce(lambda acc, x: acc * x, numbers)
print(product)           # 120

# With initial value
total_with_init = reduce(lambda acc, x: acc + x, numbers, 100)
print(total_with_init)   # 115 (100 + 15)

# Python built-in: sum() is preferred for simple cases
print(sum(numbers))      # 15
print(max(numbers))      # 5
print(min(numbers))      # 1


# =============================================================================
# 4. CHAINING OPERATIONS (Java Stream pipeline)
# =============================================================================

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Java:
# data.stream()
#     .filter(n -> n % 2 == 0)
#     .map(n -> n * n)
#     .reduce(0, Integer::sum)

# Python: list comprehension approach (readable, Pythonic)
result = sum(x ** 2 for x in data if x % 2 == 0)
print(result)   # 4+16+36+64+100 = 220

# Or with map/filter chain:
result2 = reduce(lambda a, b: a + b,
                 map(lambda x: x ** 2,
                     filter(lambda x: x % 2 == 0, data)))
print(result2)  # 220


# =============================================================================
# 5. GENERATORS (lazy evaluation - like Java Streams are lazy)
# =============================================================================

# Generator function - uses 'yield' instead of 'return'
def count_up(start, end):
    current = start
    while current <= end:
        yield current         # pause and return value, resume next time
        current += 1

# Works like an iterator but generates values lazily (memory efficient)
counter = count_up(1, 5)
print(next(counter))   # 1
print(next(counter))   # 2

for n in count_up(1, 5):
    print(n, end=" ")    # 1 2 3 4 5
print()

# Generator expression (like list comprehension but lazy)
# square_gen = (x**2 for x in range(1000000))  # doesn't compute all at once!
# print(next(square_gen))   # 0
# print(next(square_gen))   # 1


# =============================================================================
# 6. ZIP  (combining iterables - like Java's zipped streams)
# =============================================================================

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
grades = ["B", "A", "C"]

# Java: IntStream.range(0, names.size()).mapToObj(i -> names.get(i) + ": " + scores.get(i))
paired = list(zip(names, scores))
print(paired)   # [('Alice', 85), ('Bob', 92), ('Charlie', 78)]

# Zip three lists
all_together = list(zip(names, scores, grades))
print(all_together)  # [('Alice', 85, 'B'), ('Bob', 92, 'A'), ('Charlie', 78, 'C')]

# Unzip (reverse of zip)
unzipped_names, unzipped_scores = zip(*paired)
print(list(unzipped_names))   # ['Alice', 'Bob', 'Charlie']


# =============================================================================
# 7. ANY / ALL  (short-circuit evaluation)
# =============================================================================

nums = [2, 4, 6, 8, 10]

# Java: nums.stream().allMatch(n -> n % 2 == 0)
print(all(x % 2 == 0 for x in nums))   # True  - all even
print(any(x > 5 for x in nums))         # True  - some > 5
print(all(x > 5 for x in nums))         # False - not all > 5


# =============================================================================
# 8. DECORATORS (Python-unique - like Java Annotations but more powerful)
# =============================================================================

import time
import functools

# A decorator wraps a function to add behavior
# Similar concept to AOP (Aspect-Oriented Programming) in Spring/Java

def timer(func):
    """Decorator to measure execution time"""
    @functools.wraps(func)   # preserves original function metadata
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


def logger(func):
    """Decorator to log function calls"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper


@timer        # applies timer decorator  (like @Aspect in Spring)
@logger       # applies logger decorator (stacked decorators)
def add_numbers(a, b):
    return a + b


result = add_numbers(3, 4)
# Logs: Calling add_numbers...
# Logs: add_numbers returned 7
# Logs: add_numbers took ... seconds


# =============================================================================
# 9. SORTED WITH KEY  (like Java Comparator)
# =============================================================================

students = [
    {"name": "Alice", "grade": 85, "age": 20},
    {"name": "Bob",   "grade": 92, "age": 19},
    {"name": "Carol", "grade": 85, "age": 21},
    {"name": "Dave",  "grade": 78, "age": 22},
]

# Sort by grade (single key)
# Java: students.sort(Comparator.comparingInt(s -> s.getGrade()))
by_grade = sorted(students, key=lambda s: s["grade"])
for s in by_grade:
    print(f"{s['name']}: {s['grade']}")

# Sort by grade desc, then by name asc
# Java: Comparator.comparingInt(Student::getGrade).reversed().thenComparing(Student::getName)
by_grade_name = sorted(students, key=lambda s: (-s["grade"], s["name"]))
for s in by_grade_name:
    print(f"{s['name']}: {s['grade']}")

from operator import itemgetter
# Even cleaner with itemgetter:
by_name = sorted(students, key=itemgetter("name"))
