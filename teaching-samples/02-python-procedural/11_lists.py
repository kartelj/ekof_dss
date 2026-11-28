"""
Lists: indexes, slices and changes, loops over a list, a list as an argument, and a list of lists.

    python 11_lists.py
"""

from helpers.list_helper import average

numbers = [24, 48, 96, 192, 36, 72, 144]
print(numbers[0], numbers[-1], len(numbers))   # 24 144 7
print(numbers[1:4])                            # [48, 96, 192]   from index 1 up to 4 - 4 is not included
print(numbers[:2], numbers[-2:])               # [24, 48] [72, 144]

numbers[0] = 25                                # an element gets a new value
numbers.append(288)                            # a new element is added at the end
print(numbers)                                 # [25, 48, 96, 192, 36, 72, 144, 288]

seasons = ["spring", "summer", "autumn", "winter"]
for s in seasons:                              # s is the element itself
    print(s)
for i, s in enumerate(seasons):                # the index and the element together
    print(f"{i}: {s}")

marks = [9.7, 9.4, 9.6, 9.9]
print(f"{average(marks):.2f}")                 # 9.65   our own function, from helpers/list_helper.py
print(min(marks), max(marks), sorted(marks))   # 9.4 9.9 [9.4, 9.6, 9.7, 9.9]   the built-in ones

# a list of lists is a table: the sales of three shops in three months
sales = [
    [120, 135, 150],
    [80, 95, 70],
    [200, 210, 190],
]
print(sales[1], sales[1][2], len(sales))       # [80, 95, 70] 70 3

total = 0
for row in sales:                              # a loop inside a loop goes through all the cells
    for value in row:
        total += value
print(total)                                   # 1250
