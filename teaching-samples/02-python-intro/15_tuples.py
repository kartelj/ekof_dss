"""
Tuples: a few values that belong together, and a function with two results.

    python 15_tuples.py
"""

product = ("notebook", 1250.0)             # a tuple: values in parentheses, with commas
print(product[0])                          # notebook
name, price = product                      # unpacking: one name for every element
print(name, price)                         # notebook 1250.0
# product[1] = 990.0 would stop the program with a TypeError: a tuple cannot be changed


def min_max(arr):
    return min(arr), max(arr)              # two results, given back as one tuple


lowest, highest = min_max([24, 48, 96])
print(lowest, highest)                     # 24 96

price_list = {"notebook": 1250, "pen": 120}
for pair in price_list.items():            # items() gives the pairs of a dictionary as tuples
    print(pair)                            # ('notebook', 1250), then ('pen', 120)
for name, price in price_list.items():     # ... and the loop unpacks each of them
    print(name, price)                     # notebook 1250, then pen 120
