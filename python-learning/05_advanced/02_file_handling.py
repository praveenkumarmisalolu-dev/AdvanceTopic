# =============================================================================
# PYTHON FOR JAVA DEVELOPERS - Lesson 8: File Handling & Practical Examples
# =============================================================================

import os
import json
import csv
import tempfile

# =============================================================================
# 1. FILE READING & WRITING
# =============================================================================

# --- Write to file ---
# Java: try (FileWriter fw = new FileWriter("file.txt")) { fw.write("Hello"); }
with open("example.txt", "w") as f:       # "w" = write, creates/overwrites
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.writelines(["Line 3\n", "Line 4\n"])  # write multiple lines

# --- Append to file ---
with open("example.txt", "a") as f:       # "a" = append
    f.write("Line 5\n")

# --- Read entire file ---
# Java: Files.readString(Path.of("file.txt"))
with open("example.txt", "r") as f:       # "r" = read (default)
    content = f.read()
    print(content)

# --- Read line by line (memory-efficient for large files) ---
# Java: try (BufferedReader br = ...) { while ((line = br.readLine()) != null) ... }
with open("example.txt") as f:
    for line in f:                         # iterate directly! very Pythonic
        print(line.strip())               # strip() removes the \n

# --- Read all lines into a list ---
with open("example.txt") as f:
    lines = f.readlines()                 # list of strings with \n
    lines = [line.strip() for line in lines]  # clean version

# Cleanup
os.remove("example.txt")


# =============================================================================
# 2. CSV FILES
# =============================================================================

csv_file = "students.csv"

# Write CSV
with open(csv_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Grade", "City"])   # header
    writer.writerows([
        ["Alice", 90, "NYC"],
        ["Bob", 85, "LA"],
        ["Charlie", 92, "Chicago"]
    ])

# Read CSV
with open(csv_file, "r") as f:
    reader = csv.DictReader(f)           # reads as dicts with column names as keys
    for row in reader:
        print(f"{row['Name']}: {row['Grade']}")

os.remove(csv_file)


# =============================================================================
# 3. JSON FILES
# =============================================================================

data = {
    "employees": [
        {"id": 1, "name": "Alice", "dept": "Engineering"},
        {"id": 2, "name": "Bob", "dept": "Marketing"},
    ]
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json") as f:
    loaded = json.load(f)
    for emp in loaded["employees"]:
        print(f"ID {emp['id']}: {emp['name']} ({emp['dept']})")

os.remove("data.json")


# =============================================================================
# 4. PRACTICAL EXAMPLE: Mini Employee Manager
# =============================================================================

class EmployeeManager:
    """Manages employee records stored in a JSON file."""

    def __init__(self, filepath="employees.json"):
        self.filepath = filepath
        self.employees = self._load()

    def _load(self):
        if os.path.exists(self.filepath):
            with open(self.filepath) as f:
                return json.load(f)
        return []

    def _save(self):
        with open(self.filepath, "w") as f:
            json.dump(self.employees, f, indent=2)

    def add_employee(self, name, department, salary):
        emp_id = max((e["id"] for e in self.employees), default=0) + 1
        employee = {
            "id": emp_id,
            "name": name,
            "department": department,
            "salary": salary
        }
        self.employees.append(employee)
        self._save()
        print(f"Added employee: {name} (ID: {emp_id})")
        return employee

    def find_by_department(self, department):
        return [e for e in self.employees if e["department"] == department]

    def get_salary_stats(self):
        if not self.employees:
            return {}
        salaries = [e["salary"] for e in self.employees]
        return {
            "min": min(salaries),
            "max": max(salaries),
            "avg": sum(salaries) / len(salaries),
            "total": sum(salaries)
        }

    def give_raise(self, emp_id, percentage):
        for emp in self.employees:
            if emp["id"] == emp_id:
                old_salary = emp["salary"]
                emp["salary"] = round(old_salary * (1 + percentage / 100), 2)
                self._save()
                print(f"Raised {emp['name']} salary from {old_salary} to {emp['salary']}")
                return
        raise ValueError(f"Employee ID {emp_id} not found")

    def display_all(self):
        print(f"\n{'ID':<5} {'Name':<15} {'Department':<15} {'Salary':>10}")
        print("-" * 50)
        for emp in self.employees:
            print(f"{emp['id']:<5} {emp['name']:<15} {emp['department']:<15} ${emp['salary']:>9,.2f}")


# Demo
manager = EmployeeManager("demo_employees.json")
manager.add_employee("Alice", "Engineering", 90000)
manager.add_employee("Bob", "Marketing", 75000)
manager.add_employee("Charlie", "Engineering", 95000)
manager.add_employee("Diana", "HR", 65000)

manager.display_all()

eng_team = manager.find_by_department("Engineering")
print(f"\nEngineering team: {[e['name'] for e in eng_team]}")

stats = manager.get_salary_stats()
print(f"\nSalary stats: avg=${stats['avg']:,.2f}, min=${stats['min']:,}, max=${stats['max']:,}")

manager.give_raise(1, 10)   # Give Alice a 10% raise
manager.display_all()

# Cleanup
if os.path.exists("demo_employees.json"):
    os.remove("demo_employees.json")
