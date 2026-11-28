"""
Functions that work with lists.

Python already has built-in functions for these tasks (min, max, sum, len ...).
They are written here "by hand" to practise loops.
"""


def average(arr: list[float]) -> float:
    r = 0
    for x in arr:
        r += x
    return r / len(arr)


def minimum(arr: list[float]) -> float:
    res = arr[0]
    for x in arr:
        if x < res:
            res = x
    return res


def maximum(arr: list[float]) -> float:
    res = arr[0]
    for x in arr:
        if x > res:
            res = x
    return res


def total(arr: list[float]) -> float:
    s = 0
    for x in arr:
        s += x
    return s
