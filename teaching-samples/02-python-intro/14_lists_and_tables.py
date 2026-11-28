"""
A list as an argument of a function, and a list of lists: a table.

    python 14_lists_and_tables.py
"""


def average(arr: list[float]) -> float:
    """Returns the average of the numbers of the list."""
    r = 0
    for x in arr:
        r += x
    return r / len(arr)


marks = [9.7, 9.4, 9.6, 9.9]
print(average(marks))                          # 9.65
print(average([120, 80, 200, 150]))            # 137.5
print(sum(marks) / len(marks))                 # 9.65   the same, with the built-in function sum()

# a list of lists is a table: the sales of three shops in three months
sales = [
    [120, 135, 150],                           # row 0: the first shop in January, February and March
    [80, 95, 70],                              # row 1: the second shop
    [200, 210, 190],                           # row 2: the third shop
]
print(sales[1])                                # [80, 95, 70]   a whole row
print(sales[1][2])                             # 70             row 1, column 2
print(len(sales))                              # 3              the number of rows

total = 0
for row in sales:                              # a loop inside a loop goes through all the cells
    for value in row:
        total += value
print(total)                                   # 1250
