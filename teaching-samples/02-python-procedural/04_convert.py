"""
When a text is not a number: int() stops the program with a ValueError.

    python 04_convert.py

Type 12, then start the program again and type abc, then 2.5 - and read the error message
from the bottom up. How a program catches such an error itself, with try - except, was shown
in the introduction to Python (10_errors.py).
"""

text = input("A whole number: ")
n = int(text)              # "abc" or "2.5" cannot become a whole number
print(n, "+ 1 =", n + 1)
