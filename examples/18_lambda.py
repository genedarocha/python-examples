"""
18_lambda.py
Demonstrates lambda (anonymous) functions in Python.
"""

# Lambda function to add two numbers
add = lambda x, y: x + y
print("Sum:", add(5, 3))

# Using lambda with map
numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares) 