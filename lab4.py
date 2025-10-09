
# 
# 1. Python Iterators and Generators
# 

def generate_squares(n):
    for i in range(1, n + 1):
        yield i * i

def even_numbers(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i

def divisible_by_3_and_4(n):
    for i in range(n + 1):
        if i % 3 == 0 and i % 4 == 0:
            yield i

def squares(a, b):
    for i in range(a, b + 1):
        yield i ** 2

def countdown(n):
    while n >= 0:
        yield n
        n -= 1

#
# 2. Python Dates
# 
import datetime

def date_examples():
    today = datetime.date.today()
    five_days_ago = today - datetime.timedelta(days=5)
    print("\nCurrent Date:", today)
    print("5 Days Ago:", five_days_ago)

    yesterday = today - datetime.timedelta(days=1)
    tomorrow = today + datetime.timedelta(days=1)
    print("Yesterday:", yesterday)
    print("Today:", today)
    print("Tomorrow:", tomorrow)

    now = datetime.datetime.now()
    no_microseconds = now.replace(microsecond=0)
    print("Before:", now)
    print("After:", no_microseconds)

    date1 = datetime.datetime(2025, 10, 1, 12, 0, 0)
    date2 = datetime.datetime(2025, 10, 9, 12, 0, 0)
    difference = date2 - date1
    print("Difference in seconds:", difference.total_seconds())

# 
# 3. Python Math Library
# 
import math

def math_examples():
    degree = 15
    radian = math.radians(degree)
    print("\nRadian:", radian)

    height = 5
    base1 = 5
    base2 = 6
    area_trapezoid = ((base1 + base2) / 2) * height
    print("Area of trapezoid:", area_trapezoid)

    n = 4
    s = 25
    area_polygon = (n * s**2) / (4 * math.tan(math.pi / n))
    print("Area of polygon:", area_polygon)

    base = 5
    height_para = 6
    area_parallelogram = base * height_para
    print("Area of parallelogram:", area_parallelogram)

#
# 4. Python JSON Parsing
# 
import json

def json_parsing():
    sample_data = {
        "imdata": [
            {"l1PhysIf": {"attributes": {
                "dn": "topology/pod-1/node-201/sys/phys-[eth1/33]",
                "descr": "", "speed": "inherit", "mtu": "9150"}}},
            {"l1PhysIf": {"attributes": {
                "dn": "topology/pod-1/node-201/sys/phys-[eth1/34]",
                "descr": "", "speed": "inherit", "mtu": "9150"}}},
            {"l1PhysIf": {"attributes": {
                "dn": "topology/pod-1/node-201/sys/phys-[eth1/35]",
                "descr": "", "speed": "inherit", "mtu": "9150"}}}
        ]
    }

    print("\nInterface Status")
    print("=" * 80)
    print(f"{'DN':50} {'Description':20} {'Speed':6} {'MTU':6}")
    print("-" * 80)

    for item in sample_data["imdata"]:
        attributes = item["l1PhysIf"]["attributes"]
        dn = attributes["dn"]
        descr = attributes["descr"]
        speed = attributes["speed"]
        mtu = attributes["mtu"]
        print(f"{dn:50} {descr:20} {speed:6} {mtu:6}")

#
# MAIN EXECUTION
#
if __name__ == "__main__":
    print("Squares up to 5:")
    for x in generate_squares(5):
        print(x, end=" ")

    print("\n\nEven numbers up to 10:")
    print(", ".join(str(x) for x in even_numbers(10)))

    print("\n\nDivisible by 3 and 4 up to 50:")
    for x in divisible_by_3_and_4(50):
        print(x, end=" ")

    print("\n\nSquares from 3 to 7:")
    for x in squares(3, 7):
        print(x, end=" ")

    print("\n\nCountdown from 5:")
    for x in countdown(5):
        print(x, end=" ")

    date_examples()
    math_examples()
    json_parsing()

