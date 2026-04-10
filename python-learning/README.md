# Python Learning Path for Java Developers

A structured guide to learn Python by leveraging your existing Java knowledge.

## Structure

```
python-learning/
├── 01_basics/
│   ├── 01_syntax_comparison.py    # Variables, loops, conditionals, strings
│   └── 02_functions.py            # Functions, lambdas, *args/**kwargs, decorators
├── 02_data_structures/
│   └── 01_lists_vs_arrays.py      # list, tuple, dict, set vs Java collections
├── 03_oop/
│   ├── 01_classes_and_objects.py  # Classes, inheritance, abstract, properties
│   └── 02_exception_handling.py   # try/except, custom exceptions, context managers
├── 04_functional/
│   └── 01_functional_programming.py  # map, filter, reduce, generators, decorators
└── 05_advanced/
    ├── 01_modules_and_packages.py # Imports, stdlib (math, datetime, json, os, re)
    └── 02_file_handling.py        # File I/O, CSV, JSON, practical example
```

## Key Differences: Java vs Python

| Concept | Java | Python |
|---|---|---|
| Type system | Static (declared) | Dynamic (inferred) |
| Code blocks | `{ }` | Indentation |
| Line ending | `;` | newline |
| Naming | `camelCase` | `snake_case` |
| Null value | `null` | `None` |
| Boolean | `true / false` | `True / False` |
| String format | `String.format()` | f-strings `f"{var}"` |
| Constructor | `ClassName()` | `__init__(self)` |
| `this` keyword | `this` | `self` (explicit parameter) |
| `toString()` | `@Override toString()` | `__str__(self)` |
| Main method | `public static void main` | `if __name__ == "__main__"` |
| Interface | `interface` + `implements` | ABC + `@abstractmethod` |
| Access modifier | `private` / `public` | `__private` / `_protected` convention |
| Getter/Setter | Methods | `@property` decorator |
| Increment | `i++` | `i += 1` (no `++` in Python!) |
| Ternary | `x ? a : b` | `a if x else b` |
| Multi-catch | `catch (A \| B e)` | `except (A, B) as e` |

## Collection Mapping

| Java | Python |
|---|---|
| `int[]`, `ArrayList<T>` | `list` |
| `HashMap<K,V>` | `dict` |
| `HashSet<T>` | `set` |
| `LinkedList<T>` / `ArrayDeque<T>` | `collections.deque` |
| `Tuple` (no equiv) | `tuple` |
| `Stream<T>` | generator expressions, `map()`, `filter()` |

## Running Python Files

```bash
# Install Python (if not installed)
python3 --version

# Run a file
python3 01_basics/01_syntax_comparison.py

# Interactive REPL (like jshell)
python3

# Install packages (like Maven dependencies)
pip install requests pandas numpy
```

## Recommended Learning Order

1. `01_syntax_comparison.py` - Get comfortable with Python syntax
2. `02_functions.py` - Learn Python functions (very different from Java)
3. `01_lists_vs_arrays.py` - Master Python's built-in data structures
4. `01_classes_and_objects.py` - OOP in Python
5. `02_exception_handling.py` - Error handling
6. `01_functional_programming.py` - Functional features
7. `01_modules_and_packages.py` - Ecosystem and stdlib
8. `02_file_handling.py` - Practical I/O example
