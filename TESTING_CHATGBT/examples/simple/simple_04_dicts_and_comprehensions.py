"""Simple example 4: Dicts And Comprehensions"""
from pathlib import Path
import json, datetime, requests

def main():
    print("Example 4: dicts_and_comprehensions")
    case = 4
    if case == 1:
        print("Hello, world!")
    elif case == 2:
        x, y = 42, 3.14
        s = "x={}, y={}".format(x, y)
        print(s)
    elif case == 3:
        nums = [1, 2, 3]
        squares = list(map(lambda n: n*n, nums))
        print(squares)
    elif case == 4:
        d = dict((k, v) for k, v in [("a", 1), ("b", 2)])
        doubled = dict((k, v*v) for k, v in d.items())
        print(doubled)
    elif case == 5:
        def add(a, b):
            return a + b
        print(add(2, 3))
    elif case == 6:
        path = Path("tmp_simple.txt")
        path.write_text("sample")
        print(path.read_text())
        try:
            path.unlink()
        except FileNotFoundError:
            pass
    elif case == 7:
        data = {"a": 1, "b": [1, 2, 3]}
        print(json.dumps(data))
    elif case == 8:
        try:
            1/0
        except ZeroDivisionError:
            print("handled")
    elif case == 9:
        print(datetime.datetime.utcnow().isoformat())
    elif case == 10:
        try:
            r = requests.get("https://example.com", timeout=5)
            print(r.status_code)
        except Exception as e:
            print("http error", e)

if __name__ == "__main__":
    main()