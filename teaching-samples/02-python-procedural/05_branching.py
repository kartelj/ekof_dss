"""
Branching: if - elif - else, the conditional expression, and match.

    python 05_branching.py
"""

import math

# if - elif - else: the block of the first true condition is executed
number = float(input("A number: "))
if number < 100:
    comparison_result = f"{number} less than 100!"
elif number == 100:
    comparison_result = f"{number} equal to 100!"
else:
    comparison_result = f"{number} greater than 100!"
print(comparison_result)

# a conditional expression chooses between two values in one line
relation = "less than" if number < 100 else "not less than"
print(f"{number} is {relation} 100")

# match compares one value with several cases
shape = input("A shape (circle, square, rectangle): ")
x = float(input("x: "))
y = float(input("y (only for a rectangle): ") or "0")   # an empty answer means 0

match shape:
    case "circle":
        area = math.pi * x * x
    case "square":
        area = x * x
    case "rectangle":
        area = x * y
    case _:
        area = -math.inf        # the shape is not known

print(f"The area: {area:.2f}")
