"""
Local and global variables: a counter that is kept between the calls of the functions.

    python 08_global.py

The commands: i increases the counter, s shows it, q ends the program.
"""

vat_rate = 20                         # global: assigned outside of all functions


def price_with_vat(price):
    vat = price * vat_rate / 100      # price and vat are local; vat_rate is only read
    return price + vat


print(price_with_vat(500))            # 600.0

current_count = 42                    # a global variable keeps the state of the program


def show_count():
    print("Current count:", current_count)       # only reads the global variable


def increment_count():
    global current_count              # the assignment below changes the global variable
    current_count = current_count + 1


while True:
    command = input("[i]ncrease, [s]how, [q]uit: ")
    if command == "i":
        increment_count()
        show_count()
    elif command == "s":
        show_count()
    elif command == "q":
        break
