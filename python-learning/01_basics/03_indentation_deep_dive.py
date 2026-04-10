# =============================================================================
# PYTHON INDENTATION - Deep Dive for Java Developers
# =============================================================================
# In Java, curly braces {} define code blocks.
# In Python, INDENTATION (whitespace) defines code blocks.
# This is not just style — it is SYNTAX. Wrong indentation = SyntaxError.

# =============================================================================
# 1. THE GOLDEN RULE
# =============================================================================

# Java:                              # Python:
# if (x > 0) {                       if x > 0:
#     System.out.println("pos");          print("positive")
# }                                  # no closing brace needed!

x = 10

if x > 0:
    print("positive")    # indented = inside the if block
    print("still inside")
print("outside the if")  # NOT indented = outside the if block

# Standard indentation = 4 spaces (PEP 8 style guide)
# Tabs work too, but NEVER mix tabs and spaces — it causes errors!


# =============================================================================
# 2. HOW BLOCKS ARE OPENED & CLOSED
# =============================================================================

# A colon : always starts a new block.
# The block ends when indentation goes BACK to the outer level.
# There is NO closing keyword like 'end' or '}'

# Java:                              # Python:
# if (score >= 90) {                  if score >= 90:
#     grade = "A";                        grade = "A"
# } else if (score >= 80) {           elif score >= 80:
#     grade = "B";                        grade = "B"
# } else {                            else:
#     grade = "F";                        grade = "F"
# }

score = 85

if score >= 90:
    grade = "A"
    print("Excellent!")
elif score >= 80:
    grade = "B"
    print("Good job!")
elif score >= 70:
    grade = "C"
    print("Passing")
else:
    grade = "F"
    print("Needs improvement")

print(f"Grade: {grade}")    # back to outer level — runs regardless


# =============================================================================
# 3. NESTED BLOCKS — INDENTATION STACKS UP
# =============================================================================

# Java:
# for (int i = 0; i < 3; i++) {
#     for (int j = 0; j < 3; j++) {
#         if (i == j) {
#             System.out.println(i);
#         }
#     }
# }

# Python: each level adds 4 more spaces
for i in range(3):
    for j in range(3):
        if i == j:
            print(f"Match at i=j={i}")   # 12 spaces deep (3 levels)
        # end of if  ← just dedent, no closing brace
    # end of inner for
# end of outer for

# Visualizing the levels:
# Level 0 (0 spaces):  for i in range(3):
# Level 1 (4 spaces):      for j in range(3):
# Level 2 (8 spaces):          if i == j:
# Level 3 (12 spaces):             print(...)


# =============================================================================
# 4. INDENTATION IN FUNCTIONS
# =============================================================================

# Java:
# public static int factorial(int n) {
#     if (n <= 1) {
#         return 1;
#     }
#     return n * factorial(n - 1);
# }

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)   # outside the if, inside the def

print(factorial(5))   # 120


# =============================================================================
# 5. INDENTATION IN CLASSES
# =============================================================================

# Java:
# public class Car {
#     private String brand;
#
#     public Car(String brand) {
#         this.brand = brand;
#     }
#
#     public void start() {
#         System.out.println(brand + " started");
#     }
# }

class Car:                          # Level 0 — class definition
    wheels = 4                      # Level 1 — class variable

    def __init__(self, brand):      # Level 1 — method definition
        self.brand = brand          # Level 2 — method body

    def start(self):                # Level 1 — another method
        print(f"{self.brand} started")  # Level 2

    def check_fuel(self, fuel):     # Level 1
        if fuel > 0:                # Level 2
            print("Good to go")     # Level 3
        else:                       # Level 2
            print("Fill up first") # Level 3

car = Car("Toyota")
car.start()


# =============================================================================
# 6. COMMON INDENTATION ERRORS TO WATCH OUT FOR
# =============================================================================

# --- ERROR 1: IndentationError — forgot to indent ---
# if True:
# print("oops")       ← IndentationError: expected an indented block

# --- ERROR 2: IndentationError — unexpected indent ---
# print("hello")
#     print("world")  ← IndentationError: unexpected indent

# --- ERROR 3: Inconsistent indentation (mixing spaces and tabs) ---
# def foo():
#     print("tab")    ← TAB
#         print("spaces") ← SPACES → TabError

# --- Correct version ---
def foo():
    print("consistent")  # all 4 spaces, no tabs


# =============================================================================
# 7. ONE-LINERS — When blocks are on the same line
# =============================================================================

# Python ALLOWS single-line blocks for very simple statements
# (but 4-space-indented form is always preferred for readability)

if x > 0: print("positive")             # valid but not recommended

y = 5
result = "even" if y % 2 == 0 else "odd"  # ternary — not a block, different syntax


# =============================================================================
# 8. PASS — Empty block placeholder (Java has empty {})
# =============================================================================

# Java can have empty blocks:   if (x > 0) {}
# Python blocks MUST have at least one statement. Use 'pass' for empty blocks.

def not_implemented_yet():
    pass                   # placeholder — does nothing, prevents SyntaxError

class EmptyClass:
    pass                   # valid empty class

if False:
    pass                   # valid empty if block


# =============================================================================
# 9. CONTINUATION — Long lines spanning multiple lines
# =============================================================================

# Java uses ; to end statements, so line breaks are free
# Python uses newlines as statement ends — use \ or () to continue

# Using backslash \
total = 1 + \
        2 + \
        3
print(total)  # 6

# Using parentheses () — preferred and more common
total = (1 +
         2 +
         3)
print(total)  # 6

# Long function calls / lists — open paren allows free line breaks
names = [
    "Alice",
    "Bob",
    "Charlie",
    "Diana",
]  # trailing comma is fine and encouraged

result = max(
    100,
    200,
    300,
)


# =============================================================================
# 10. SIDE-BY-SIDE FULL COMPARISON
# =============================================================================

# ---- Java version ----
# public class Example {
#     public static void main(String[] args) {
#         int[] numbers = {1, 2, 3, 4, 5};
#         int sum = 0;
#
#         for (int n : numbers) {
#             if (n % 2 == 0) {
#                 sum += n;
#             }
#         }
#
#         if (sum > 5) {
#             System.out.println("Big sum: " + sum);
#         } else {
#             System.out.println("Small sum: " + sum);
#         }
#     }
# }

# ---- Python version ----
numbers = [1, 2, 3, 4, 5]
total = 0

for n in numbers:
    if n % 2 == 0:
        total += n

if total > 5:
    print(f"Big sum: {total}")
else:
    print(f"Small sum: {total}")

# Output: Big sum: 6  (2 + 4 = 6)


# =============================================================================
# SUMMARY
# =============================================================================
# 1. Colon (:) opens a new block — always after if/elif/else/for/while/def/class
# 2. Indent 4 spaces to go inside the block
# 3. Dedent (go back to previous level) to exit the block
# 4. No closing brace, no 'end' keyword — just dedent
# 5. Use 'pass' for empty blocks
# 6. NEVER mix tabs and spaces (use spaces only — PEP 8)
# 7. Nested blocks = nested indentation levels (each level = +4 spaces)
