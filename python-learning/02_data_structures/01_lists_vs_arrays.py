# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 3: Data Structures
# =============================================================================
# Java has arrays, ArrayList, LinkedList, HashMap, HashSet, etc.
# Python has: list, tuple, dict, set (built-in, no imports needed!)

# =============================================================================
# 1. LIST  (like Java ArrayList<Object> - dynamic, ordered, allows duplicates)
# =============================================================================

# Java: List<Integer> nums = new ArrayList<>(Arrays.asList(1, 2, 3));
nums = [1, 2, 3, 4, 5]

# --- Access ---
print(nums[0])          # 1       (first element)
print(nums[-1])         # 5       (last element - no Java equivalent directly)
print(nums[1:3])        # [2, 3]  (slicing - like subList but easier)
print(nums[:3])         # [1, 2, 3]
print(nums[2:])         # [3, 4, 5]
print(nums[::-1])       # [5, 4, 3, 2, 1]  (reverse!)

# --- Modify ---
nums.append(6)          # add to end     (Java: list.add(6))
nums.insert(0, 0)       # insert at index (Java: list.add(0, 0))
nums.remove(3)          # remove by VALUE (Java: list.remove(Integer.valueOf(3)))
popped = nums.pop()     # remove & return last element
popped_at = nums.pop(0) # remove & return at index

# --- Search ---
fruits = ["apple", "banana", "cherry", "banana"]
print("banana" in fruits)        # True  (Java: list.contains("banana"))
print(fruits.index("banana"))    # 1     (Java: list.indexOf("banana"))
print(fruits.count("banana"))    # 2     (no direct Java List equivalent)

# --- Sort ---
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()                   # in-place sort (Java: Collections.sort(list))
print(numbers)                   # [1, 1, 2, 3, 4, 5, 6, 9]

sorted_nums = sorted(numbers, reverse=True)  # returns new sorted list
print(sorted_nums)

# --- Size ---
print(len(fruits))               # Java: fruits.size()

# --- List comprehension (powerful Python feature!) ---
# Java equivalent: stream().filter().map().collect()

squares = [x**2 for x in range(1, 6)]
print(squares)                   # [1, 4, 9, 16, 25]

evens = [x for x in range(20) if x % 2 == 0]
print(evens)                     # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transform and filter in one line:
names = ["alice", "bob", "charlie", "dave"]
long_upper = [name.upper() for name in names if len(name) > 3]
print(long_upper)                # ['ALICE', 'CHARLIE', 'DAVE']

# Java equivalent:
# names.stream()
#      .filter(n -> n.length() > 3)
#      .map(String::toUpperCase)
#      .collect(Collectors.toList());

# --- Nested lists (2D arrays) ---
matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
print(matrix[1][2])   # 6 (row 1, col 2)

flat = [num for row in matrix for num in row]
print(flat)           # [1, 2, 3, 4, 5, 6, 7, 8, 9]


# =============================================================================
# 2. TUPLE  (immutable list - no Java equivalent, similar to final arrays)
# =============================================================================

point = (3, 4)              # immutable once created
x, y = point                # unpacking
print(x, y)                 # 3 4

# Tuples are faster than lists and used for fixed data (like coordinates, RGB)
rgb = (255, 128, 0)
r, g, b = rgb

# Single-element tuple needs trailing comma!
single = (42,)              # this is a tuple
not_tuple = (42)            # this is just int 42


# =============================================================================
# 3. DICTIONARY  (like Java HashMap<K, V>)
# =============================================================================

# Java: Map<String, Integer> scores = new HashMap<>();
#       scores.put("Alice", 95);
scores = {"Alice": 95, "Bob": 87, "Charlie": 92}

# --- Access ---
print(scores["Alice"])              # 95  (KeyError if not found)
print(scores.get("Dave"))          # None (no exception if not found)
print(scores.get("Dave", 0))       # 0   (default value)

# --- Modify ---
scores["Dave"] = 88                # add or update (Java: put())
scores.update({"Eve": 91, "Bob": 90})  # merge another dict

# --- Check key existence ---
print("Alice" in scores)           # True  (Java: map.containsKey("Alice"))

# --- Remove ---
del scores["Dave"]                 # Java: map.remove("Dave")
removed = scores.pop("Bob", None)  # remove and return, None if not found

# --- Iterate ---
for key in scores:                 # iterate keys (Java: map.keySet())
    print(key)

for key, value in scores.items():  # iterate key-value pairs (Java: entrySet())
    print(f"{key}: {value}")

print(list(scores.keys()))         # ['Alice', 'Charlie', 'Eve']
print(list(scores.values()))       # [95, 92, 91]

# --- Dict comprehension ---
squares_dict = {x: x**2 for x in range(1, 6)}
print(squares_dict)                # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# --- Nested dict ---
employees = {
    "E001": {"name": "Alice", "dept": "Engineering", "salary": 90000},
    "E002": {"name": "Bob",   "dept": "Marketing",   "salary": 75000},
}
print(employees["E001"]["name"])   # Alice


# =============================================================================
# 4. SET  (like Java HashSet - unordered, unique elements)
# =============================================================================

# Java: Set<String> set = new HashSet<>(Arrays.asList("a", "b", "c"));
fruits_set = {"apple", "banana", "cherry", "apple"}  # duplicates removed
print(fruits_set)                  # {'apple', 'banana', 'cherry'}

fruits_set.add("mango")
fruits_set.remove("banana")        # KeyError if not found
fruits_set.discard("banana")       # no error if not found

print("apple" in fruits_set)       # True  (O(1) lookup - like Java HashSet)

# Set operations (very powerful!)
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(set_a | set_b)   # union        {1,2,3,4,5,6,7,8}  (Java: addAll)
print(set_a & set_b)   # intersection {4, 5}              (Java: retainAll)
print(set_a - set_b)   # difference   {1, 2, 3}           (Java: removeAll)
print(set_a ^ set_b)   # symmetric diff {1,2,3,6,7,8}


# =============================================================================
# 5. SUMMARY - Java vs Python Collections
# =============================================================================
# Java                    | Python
# ------------------------|---------
# int[]                   | list (or array module for typed arrays)
# ArrayList<T>            | list
# LinkedList<T>           | collections.deque
# HashMap<K,V>            | dict
# LinkedHashMap<K,V>      | dict (Python 3.7+ maintains insertion order)
# TreeMap<K,V>            | sorted dict or sortedcontainers
# HashSet<T>              | set
# LinkedHashSet<T>        | dict.keys() view (maintains order)
# Stack<T>                | list (with append/pop)
# Queue<T>                | collections.deque
# PriorityQueue<T>        | heapq module
# Immutable List          | tuple
