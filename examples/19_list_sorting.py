"""
19_list_sorting.py
Demonstrates sorting lists with custom keys in Python.
"""

# List of tuples (name, age)
people = [
    ("Alice", 30),
    ("Bob", 25),
    ("Charlie", 35)
]

# Sort by name (default)
sorted_by_name = sorted(people)
print("Sorted by name:", sorted_by_name)

# Sort by age using a lambda as key
sorted_by_age = sorted(people, key=lambda person: person[1])
print("Sorted by age:", sorted_by_age) 