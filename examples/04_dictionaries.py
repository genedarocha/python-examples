"""
04_dictionaries.py
Demonstrates dictionary creation, access, and iteration in Python.
"""

# Creating a dictionary with key-value pairs
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Accessing values by key
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

# Iterating over dictionary items
print("All key-value pairs:")
for key, value in person.items():
    print(key, ":", value) 