"""
15_inheritance.py
Demonstrates class inheritance in Python.
"""

class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(f"{self.name} makes a sound.")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says meow!")

# Create instances
animal = Animal("Generic Animal")
cat = Cat("Whiskers")

animal.speak()
cat.speak() 