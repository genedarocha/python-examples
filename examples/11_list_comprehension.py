"""
11_list_comprehension.py
Demonstrates list comprehensions in Python.
"""

# Create a list of squares using a for loop
squares_loop = []
for x in range(10):
    squares_loop.append(x ** 2)
print("Squares using loop:", squares_loop)

# Create a list of squares using list comprehension
squares_comp = [x ** 2 for x in range(10)]
print("Squares using list comprehension:", squares_comp) 