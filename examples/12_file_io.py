"""
12_file_io.py
Demonstrates reading from and writing to files in Python.
"""

# Writing to a file
with open("sample.txt", "w") as f:
    f.write("Hello, file!\nThis is a test.")

# Reading from a file
with open("sample.txt", "r") as f:
    content = f.read()
    print("File content:")
    print(content) 