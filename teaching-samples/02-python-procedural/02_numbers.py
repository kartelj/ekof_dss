"""
Variables, types and numbers: int, float and Decimal; arithmetic, comparison and logical operators.

    python 02_numbers.py
"""

import math                                 # two modules that come with Python;
from decimal import Decimal                 # import is explained later in the lecture

count = 42
print(count, type(count))                   # 42 <class 'int'>
count = count + 1
print(count)                                # 43

# an int has no upper limit, a float has small errors, a Decimal calculates exactly
print(math.factorial(30))                   # 265252859812191058636308480000000
print(0.1 + 0.2)                            # 0.30000000000000004
print(0.1 + 0.2 == 0.3)                     # False
print(Decimal("0.1") + Decimal("0.2"))      # 0.3

price = Decimal("19.99")
print(price * 3)                            # 59.97

# arithmetic
print(17 / 5, 17 // 5, 17 % 5, 2 ** 10)     # 3.4 3 2 1024
x = 10
x += 2                                      # the same as x = x + 2
print(x)                                    # 12

# comparison and logical operators
age = 25
income = 40000
print(age >= 18 and income > 50000)         # False    and: both conditions must be true
print(age >= 18 or income > 50000)          # True     or: at least one must be true
print(not age >= 18)                        # False    not: the opposite
print(18 <= age < 65)                       # True
