"""
13_functions_args_kwargs.py
Demonstrates the use of *args and **kwargs in Python functions.
"""

def example_func(*args, **kwargs):
    """Prints all positional and keyword arguments."""
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

# Call the function with various arguments
example_func(1, 2, 3, name="Alice", age=30) 