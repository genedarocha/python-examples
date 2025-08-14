"""
20_json.py
Demonstrates JSON serialization and deserialization in Python.
"""

import json

# Python dictionary
data = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Serialize to JSON string
json_str = json.dumps(data)
print("JSON string:", json_str)

# Deserialize back to Python dictionary
data2 = json.loads(json_str)
print("Deserialized:", data2) 