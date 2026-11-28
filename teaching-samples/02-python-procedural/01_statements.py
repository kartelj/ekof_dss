"""
Statements, blocks, comments and names: a program is executed from the top down.

    python 01_statements.py
"""

# a comment: Python ignores everything from the sign # to the end of the line
amount = 12500

if amount > 10000:
    print("A large order.")          # these two lines are a block: they are
    print("The discount is 5 %.")    # executed only if the condition is true
print("Done.")                       # not indented, so not a part of the block

# a long statement may continue on the next lines, as long as it is inside parentheses
unit_price = 250.0
quantity = 3
total_price = (
    unit_price * quantity
    - 50.0                           # a discount of 50
)
print(total_price)                   # 700.0

# Python is case sensitive: total_price and Total_Price are two different names.
# Remove the # from the next line, and run the program again: NameError.
# print(Total_Price)
