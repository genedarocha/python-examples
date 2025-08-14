"""
14_classes.py
Demonstrates defining and using classes in Python.
"""

class Dog:
    """A simple Dog class."""
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says woof!")

# Create an instance of Dog
my_dog = Dog("Buddy", 4)
print(f"My dog's name is {my_dog.name} and he is {my_dog.age} years old.")
my_dog.bark() 