"""
Loops: the factorial three times - while, a loop with the condition at the end, and for -
and break and continue.

    python 06_loops.py
"""

n = int(input("n: "))

# while: the condition is checked before every repetition
i = 1
fact = 1
while i <= n:
    fact = fact * i
    i += 1              # without this line the loop would never end
print(f"while:      {n}! = {fact}")

# while True with break: the condition is checked at the end, so the block runs at least once
i = 1
fact = 1
while True:
    fact *= i
    i += 1
    if i > n:           # the loop continues while i <= n
        break
print(f"while True: {n}! = {fact}")

# for with range: i takes the values 1, 2, ..., n
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"for:        {n}! = {fact}")

# continue skips the rest of one repetition, break leaves the loop
total = 0
for k in range(1, 100):
    if k % 2 == 0:
        continue          # an even number: skip it and go on with the next k
    total += k
    if total > 20:
        break             # the sum is large enough: leave the loop
print(k, total)           # 9 25    (25 is 1 + 3 + 5 + 7 + 9)
