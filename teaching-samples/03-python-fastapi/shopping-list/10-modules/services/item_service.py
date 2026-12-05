"""
The item service: the functions that a page calls when it needs the items of the shopping list.

The items are kept in the variable _items of this module, so every page works with the same list.
They live in the memory of the program: the changes are lost when the application restarts.
A page does not need to know where the items are kept: it only calls the functions of this module.
"""

# the items of the list (the underscore at the beginning of the name: only the functions of this module use it)
_items = [
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def get_items() -> list[dict]:
    """Returns all the items."""
    return _items


def get_item(number: int) -> dict | None:
    """Returns the item at the position number (counted from 0), or None if there is no such item."""
    if number < 0 or number >= len(_items):
        return None
    return _items[number]


def add_item(name: str, price: int) -> None:
    """Appends a new item to the list."""
    _items.append({"name": name, "price": price})


def clear_items() -> None:
    """Removes all the items."""
    global _items  # the function gives the variable of the module a new value
    _items = []


def total_price() -> int:
    """The sum of the prices of all the items."""
    total = 0
    for item in _items:
        total = total + item["price"]
    return total
