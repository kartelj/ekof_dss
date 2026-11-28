"""
Modules and packages: the functions of the package helpers (the folder helpers), imported in three ways.

    python 10_modules.py
"""

import helpers.list_helper                           # 1. the module, with its full name
from helpers import list_helper, mathematics         # 2. the module, taken from its package
from helpers.list_helper import maximum, minimum     # 3. the functions themselves

numbers = [7, 5, 9]
print(helpers.list_helper.minimum(numbers))          # 5     package.module.function
print(list_helper.minimum(numbers))                  # 5     module.function
print(minimum(numbers), maximum(numbers))            # 5 9   function

print(mathematics.power(2, 10))                      # 1024.0
print(mathematics.power(2, -1))                      # 0.5
print(mathematics.factorial(5))                      # 120
