# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 5: Exception Handling
# =============================================================================

# =============================================================================
# 1. BASIC TRY-EXCEPT (Java's try-catch)
# =============================================================================

# Java:
# try {
#     int result = 10 / 0;
# } catch (ArithmeticException e) {
#     System.out.println("Error: " + e.getMessage());
# } finally {
#     System.out.println("Always runs");
# }

try:
    result = 10 / 0
except ZeroDivisionError as e:     # like Java's catch (ArithmeticException e)
    print(f"Error: {e}")           # division by zero
finally:
    print("This always runs")      # like Java's finally


# =============================================================================
# 2. MULTIPLE EXCEPT BLOCKS (Multiple catch blocks)
# =============================================================================

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None
    except TypeError as e:
        print(f"Invalid types: {e}")
        return None

print(safe_divide(10, 2))    # 5.0
print(safe_divide(10, 0))    # Cannot divide by zero! None
print(safe_divide(10, "a"))  # Invalid types... None


# =============================================================================
# 3. CATCHING MULTIPLE EXCEPTIONS AT ONCE
# =============================================================================

def parse_input(text):
    try:
        return int(text)
    except (ValueError, TypeError) as e:  # multiple in one except (like multi-catch)
        print(f"Parse error: {e}")
        return 0

print(parse_input("42"))    # 42
print(parse_input("abc"))   # Parse error: ...  0
print(parse_input(None))    # Parse error: ...  0


# =============================================================================
# 4. ELSE BLOCK (Python-only - no Java equivalent)
# =============================================================================

# The 'else' block runs only if NO exception was raised

def read_number(text):
    try:
        number = int(text)
    except ValueError:
        print("Not a valid number")
    else:
        # This runs ONLY if no exception occurred
        print(f"Successfully parsed: {number}")
        return number
    finally:
        print("Attempt complete")   # always runs

read_number("42")    # Successfully parsed: 42, Attempt complete
read_number("abc")   # Not a valid number, Attempt complete


# =============================================================================
# 5. RAISING EXCEPTIONS
# =============================================================================

# Java: throw new IllegalArgumentException("message");
# Python: raise ValueError("message")

def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"Age must be int, got {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"Age must be between 0 and 150, got {age}")
    return age

try:
    set_age(-5)
except ValueError as e:
    print(f"ValueError: {e}")

# Re-raising exceptions (like Java's throw in catch block)
def process(data):
    try:
        result = int(data)
    except ValueError:
        print("Logging the error...")
        raise   # re-raises the same exception


# =============================================================================
# 6. CUSTOM EXCEPTIONS
# =============================================================================

# Java: public class InsufficientFundsException extends Exception { ... }

class InsufficientFundsError(Exception):   # extend Exception
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Insufficient funds: balance={balance}, requested={amount}")


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return amount


account = BankAccount(100)
try:
    account.withdraw(200)
except InsufficientFundsError as e:
    print(f"Custom error caught: {e}")
    print(f"Balance was: {e.balance}, Tried to withdraw: {e.amount}")


# =============================================================================
# 7. CONTEXT MANAGERS - with statement (Java's try-with-resources)
# =============================================================================

# Java: try (FileReader fr = new FileReader("file.txt")) { ... }
# Python: with open("file.txt") as f: ...

# The with statement automatically calls __enter__ and __exit__
# __exit__ handles cleanup even if an exception occurs (like Java's AutoCloseable)

import tempfile, os

# Writing to file
with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
    temp_file = f.name
    f.write("Hello, Python!\n")
    f.write("From a Java developer!\n")
# file is automatically closed here

# Reading from file
with open(temp_file, 'r') as f:
    content = f.read()
    print(content)

os.unlink(temp_file)  # cleanup temp file

# Multiple context managers (like nested try-with-resources)
# with open("input.txt") as fin, open("output.txt", 'w') as fout:
#     fout.write(fin.read())


# =============================================================================
# 8. COMMON PYTHON EXCEPTIONS  (Java equivalents)
# =============================================================================
# Python Exception          | Java Equivalent
# --------------------------|-----------------------------------------
# Exception                 | Exception
# ValueError                | IllegalArgumentException
# TypeError                 | ClassCastException / IllegalArgumentException
# AttributeError            | NullPointerException (sort of)
# IndexError                | ArrayIndexOutOfBoundsException
# KeyError                  | NoSuchElementException (in Maps)
# FileNotFoundError         | FileNotFoundException
# IOError                   | IOException
# ZeroDivisionError         | ArithmeticException
# OverflowError             | ArithmeticException
# RecursionError            | StackOverflowError
# MemoryError               | OutOfMemoryError
# ImportError               | ClassNotFoundException
# NotImplementedError       | UnsupportedOperationException
# RuntimeError              | RuntimeException
# StopIteration             | NoSuchElementException (Iterator)
