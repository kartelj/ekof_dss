"""
Type hints: the type that a variable, a parameter or the result of a function is meant to have.

    python 13_type_hints.py
"""

quantity: int = 3                 # a hint: "quantity is meant to be a whole number"
unit_price: float = 250.0


def total_price(unit_price: float, quantity: int) -> float:
    """Returns the price of the given quantity."""
    return unit_price * quantity


print(total_price(250.0, 3))      # 750.0
quantity = "three"                # no error: Python does not check the hints when the program runs
print(quantity)                   # three
