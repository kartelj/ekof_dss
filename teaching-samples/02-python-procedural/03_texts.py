"""
Strings: joining them, f-strings, methods, and converting between texts and numbers.

    python 03_texts.py
"""

first_name = "Ana"
last_name = 'Petrović'                       # single or double quotes - no difference
full_name = first_name + " " + last_name     # + joins texts

print(full_name)                             # Ana Petrović
print(len(full_name))                        # 12 - the number of characters
print("Hello world!!!\nGoodbye.")            # \n starts a new line: two lines are written

# f-strings: every {expression} is replaced by its value
name = "notebook"
price = 1249.5
quantity = 3
print(f"{quantity} x {name}")                    # 3 x notebook
print(f"Total: {price * quantity:.2f} RSD")      # Total: 3748.50 RSD
print(f"Total: {price * quantity:,.2f}")         # Total: 3,748.50

# methods of a text give back a new text; the original stays as it was
city = "Belgrade"
print(city.upper(), city.lower(), city)          # BELGRADE belgrade Belgrade
print("  yes \n".strip())                        # yes
print("2026-10-02".split("-"))                   # ['2026', '10', '02']

# from text to numbers and back
print("12" + "3")                                # 123
print(int("12") + 3)                             # 15
print(float("2.5") * 2)                          # 5.0
print("Total: " + str(15))                       # Total: 15
