# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 1: Syntax Comparison
# =============================================================================
# Key Rule: Python uses INDENTATION instead of { } for code blocks
#           No semicolons at end of lines
#           No type declarations (dynamically typed)

# =============================================================================
# 1. VARIABLES & TYPES
# =============================================================================

# Java:  int age = 25;
#        String name = "Alice";
#        boolean isActive = true;

age = 25                  # int (inferred automatically)
name = "Alice"            # str
is_active = True          # bool (note: capital T/F unlike Java's true/false)
price = 19.99             # float
nothing = None            # null equivalent in Python

# Check type at runtime (like instanceof but for type name)
print(type(age))          # <class 'int'>
print(type(name))         # <class 'str'>

# Python naming convention: snake_case (Java uses camelCase)
# Java: firstName | Python: first_name
# Java: isActive  | Python: is_active


# =============================================================================
# 2. PRINTING OUTPUT
# =============================================================================

# Java: System.out.println("Hello " + name);
print("Hello", name)                       # Hello Alice
print(f"Hello {name}, you are {age}")      # f-string (like String.format)
print("Hello " + name + "!")               # concatenation still works


# =============================================================================
# 3. USER INPUT
# =============================================================================

# Java: Scanner sc = new Scanner(System.in); String input = sc.nextLine();
# user_input = input("Enter something: ")   # input() always returns a string
# num = int(input("Enter a number: "))      # cast to int explicitly


# =============================================================================
# 4. CONDITIONALS
# =============================================================================

# Java:
# if (age >= 18) {
#     System.out.println("Adult");
# } else if (age >= 13) {
#     System.out.println("Teen");
# } else {
#     System.out.println("Child");
# }

if age >= 18:
    print("Adult")
elif age >= 13:          # elif, not else if
    print("Teen")
else:
    print("Child")

# Python has no ternary operator ? :  but has inline if
# Java: String status = age >= 18 ? "Adult" : "Minor";
status = "Adult" if age >= 18 else "Minor"
print(status)


# =============================================================================
# 5. LOOPS
# =============================================================================

# --- For loop ---
# Java: for (int i = 0; i < 5; i++) { System.out.println(i); }
for i in range(5):        # range(5) = 0,1,2,3,4
    print(i)

for i in range(1, 6):    # 1,2,3,4,5
    print(i)

for i in range(0, 10, 2):  # 0,2,4,6,8  (step=2)
    print(i)

# --- Enhanced for (for-each) ---
# Java: for (String fruit : fruits) { ... }
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Loop with index (like Java's traditional for)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# --- While loop ---
count = 0
while count < 3:
    print(count)
    count += 1           # Python has no count++ (no ++ operator!)

# break and continue work the same as Java
for i in range(10):
    if i == 3:
        continue         # skip 3
    if i == 6:
        break            # stop at 6
    print(i)


# =============================================================================
# 6. MULTIPLE ASSIGNMENT (Python-only feature)
# =============================================================================

x, y, z = 1, 2, 3       # unpack
a, b = b, a              # swap without temp variable! (Java needs temp)


# =============================================================================
# 7. STRING OPERATIONS
# =============================================================================

s = "Hello, World!"

print(s.upper())          # HELLO, WORLD!  (like Java's toUpperCase())
print(s.lower())          # hello, world!
print(s.replace("World", "Python"))
print(s.split(", "))      # ['Hello', 'World!']  returns a list
print(len(s))             # 13  (Java: s.length())
print(s[0])               # H  (indexing - same as Java charAt(0))
print(s[0:5])             # Hello  (slicing - no Java equivalent)
print(s[-1])              # !  (negative indexing from end)
print("World" in s)       # True  (contains check - Java: s.contains("World"))
print(s.strip())          # remove leading/trailing whitespace (like Java trim())

# Multiline strings (no Java equivalent without concatenation)
multiline = """
This is
a multiline
string
"""
print(multiline)
