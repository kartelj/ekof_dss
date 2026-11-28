"""
Functions: parameters, return, default values and keyword arguments.

    python 07_functions.py
"""


def fact(n: int) -> int:
    """Calculates the factorial of n."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def power(the_base: float, exp: int = 2) -> float:
    """Raises the_base to the power exp."""
    res = 1.0
    for i in range(exp):
        res *= the_base
    return res


print(fact(5))                     # 120
print(fact(3) + fact(4))           # 30

print(power(3, 4))                 # 81.0   positional: in the order of the parameters
print(power(3))                    # 9.0    exp is left out and gets its default value 2
print(power(exp=3, the_base=2))    # 8.0    keyword arguments: by name, in any order
