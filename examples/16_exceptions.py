"""
16_exceptions.py
Demonstrates exception handling in Python.
"""

try:
    # Try dividing by zero
    result = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)
finally:
    print("This block always runs.") 