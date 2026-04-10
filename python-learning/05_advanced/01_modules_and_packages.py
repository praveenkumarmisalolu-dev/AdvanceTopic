# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 7: Modules, Packages & Standard Library
# =============================================================================

# =============================================================================
# 1. IMPORTS  (like Java's import statements)
# =============================================================================

# Java: import java.util.ArrayList;
#       import java.util.List;
#       import java.util.Collections;

import math                          # import entire module
import os                            # OS operations
import sys                           # system-specific parameters
from datetime import datetime, date  # import specific items (like Java's specific imports)
from collections import defaultdict, Counter, deque
import json                          # JSON handling (no lib needed!)
import re                            # Regular expressions

# Alias (like Java's import ... as ...)
import math as m
import os.path as path


# =============================================================================
# 2. MATH MODULE  (like java.lang.Math)
# =============================================================================

print(math.pi)              # 3.14159...
print(math.e)               # 2.71828...
print(math.sqrt(16))        # 4.0
print(math.ceil(4.2))       # 5
print(math.floor(4.9))      # 4
print(math.pow(2, 10))      # 1024.0
print(math.log(100, 10))    # 2.0 (log base 10)
print(math.factorial(5))    # 120
print(abs(-5))              # 5  (built-in, no import needed)
print(pow(2, 10))           # 1024  (built-in)
print(round(3.14159, 2))    # 3.14


# =============================================================================
# 3. DATETIME  (like java.time.LocalDateTime)
# =============================================================================

now = datetime.now()
print(now)                              # 2024-01-15 10:30:00.123456
print(now.year, now.month, now.day)    # 2024 1 15
print(now.strftime("%Y-%m-%d %H:%M"))  # 2024-01-15 10:30  (like DateTimeFormatter)

today = date.today()
print(today)                           # 2024-01-15

# Parse string to datetime (like LocalDateTime.parse())
dt = datetime.strptime("2024-01-15", "%Y-%m-%d")
print(dt)

# Date arithmetic (like Period.between())
from datetime import timedelta
tomorrow = today + timedelta(days=1)
one_week_later = today + timedelta(weeks=1)
print(tomorrow)
print(one_week_later)


# =============================================================================
# 4. COLLECTIONS MODULE  (like java.util.* specialized collections)
# =============================================================================

# --- defaultdict (like getOrDefault with auto-insertion) ---
word_count = defaultdict(int)   # default value is int() = 0
text = "hello world hello python world hello"
for word in text.split():
    word_count[word] += 1       # no KeyError! auto-initialized to 0
print(dict(word_count))         # {'hello': 3, 'world': 2, 'python': 1}

# --- Counter (like frequency map in Java) ---
counter = Counter(text.split())
print(counter)                  # Counter({'hello': 3, 'world': 2, 'python': 1})
print(counter.most_common(2))   # [('hello', 3), ('world', 2)]

# --- deque (double-ended queue - like java.util.ArrayDeque) ---
dq = deque([1, 2, 3])
dq.appendleft(0)    # add to front  (Java: addFirst())
dq.append(4)        # add to back   (Java: addLast())
print(list(dq))     # [0, 1, 2, 3, 4]
dq.popleft()        # remove from front (Java: pollFirst())
dq.pop()            # remove from back  (Java: pollLast())


# =============================================================================
# 5. OS MODULE  (file system operations - like java.io.File)
# =============================================================================

print(os.getcwd())                    # current directory  (Java: System.getProperty("user.dir"))
print(os.listdir("."))                # list directory contents
print(os.path.exists("/tmp"))         # True if path exists
print(os.path.isfile("/tmp"))         # False (it's a dir)
print(os.path.isdir("/tmp"))          # True
print(os.path.join("/home", "user", "file.txt"))  # /home/user/file.txt
print(os.path.basename("/home/user/file.txt"))    # file.txt
print(os.path.dirname("/home/user/file.txt"))     # /home/user

# Environment variables (like System.getenv())
home = os.environ.get("HOME", "/default")
print(home)

# os.makedirs("path/to/dir", exist_ok=True)   # mkdir -p equivalent
# os.remove("file.txt")                        # delete file
# os.rename("old.txt", "new.txt")              # rename file


# =============================================================================
# 6. JSON  (like Jackson/Gson in Java - but built-in!)
# =============================================================================

# Python dict -> JSON string  (like ObjectMapper.writeValueAsString())
data = {
    "name": "Alice",
    "age": 30,
    "hobbies": ["reading", "coding"],
    "address": {"city": "NYC", "zip": "10001"}
}
json_string = json.dumps(data, indent=2)
print(json_string)

# JSON string -> Python dict  (like ObjectMapper.readValue())
json_input = '{"name": "Bob", "age": 25, "active": true}'
parsed = json.loads(json_input)
print(parsed["name"])     # Bob
print(type(parsed))       # <class 'dict'>

# Read/write JSON files
import tempfile
with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
    json.dump(data, f, indent=2)  # write to file
    temp_json = f.name

with open(temp_json) as f:
    loaded = json.load(f)          # read from file
print(loaded["name"])  # Alice

os.unlink(temp_json)


# =============================================================================
# 7. REGULAR EXPRESSIONS  (like java.util.regex)
# =============================================================================

text = "Contact us at support@example.com or admin@test.org"

# Find all email addresses
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
emails = re.findall(email_pattern, text)
print(emails)   # ['support@example.com', 'admin@test.org']

# Search (find first match)
match = re.search(r'\d+', "The price is 42 dollars")
if match:
    print(match.group())    # 42

# Replace
result = re.sub(r'\d+', 'NUM', "I have 3 cats and 2 dogs")
print(result)   # I have NUM cats and NUM dogs

# Split (like Java's String.split() but with regex)
parts = re.split(r'[,;\s]+', "one,two;three four")
print(parts)    # ['one', 'two', 'three', 'four']


# =============================================================================
# 8. CREATING YOUR OWN MODULE
# =============================================================================

# In Python, any .py file IS a module
# Package = directory with __init__.py file

# my_module.py:
# def helper():
#     return "help!"

# main.py:
# import my_module
# print(my_module.helper())

# or:
# from my_module import helper
# print(helper())

# __name__ == "__main__" check (like Java's main method check)
# This block only runs when you execute THIS file directly
# It does NOT run when this file is imported as a module

if __name__ == "__main__":
    print("Running as main script")
    print("This is like Java's public static void main(String[] args)")


# =============================================================================
# 9. VIRTUAL ENVIRONMENTS & PIP  (like Java's Maven/Gradle)
# =============================================================================

# Maven pom.xml  ->  Python requirements.txt or pyproject.toml
# mvn install    ->  pip install -r requirements.txt
# Maven Central  ->  PyPI (Python Package Index)

# Commands:
# python -m venv venv              # create virtual environment (like Maven project)
# source venv/bin/activate         # activate (Mac/Linux)
# venv\Scripts\activate            # activate (Windows)
# pip install requests             # install package (like adding Maven dependency)
# pip freeze > requirements.txt    # save dependencies
# pip install -r requirements.txt  # restore dependencies

# Popular Python libraries (Java equivalents):
# requests      = Apache HttpClient (HTTP)
# SQLAlchemy    = Hibernate (ORM)
# Flask/FastAPI = Spring Boot (Web Framework)
# pytest        = JUnit (Testing)
# pandas        = Java Streams on steroids (data processing)
# numpy         = Java arrays but for math
# logging       = java.util.logging / SLF4J
