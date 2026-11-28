# Introduction to Python

Developing Software Solutions

---

## Why Python?

- A **program** is a list of instructions, written in a text file. The computer carries them out one after another.
- **Python** is one of the most widely used programming languages: data analysis, finance, automation, machine learning, web applications.
- Its programs are short and easy to read. It is free and runs on Windows, macOS and Linux.
- In this course Python builds the web applications, the services and the databases of the next modules.
- This lecture: the language, with small programs that run in the terminal. First the basics, then the pieces that the web applications of the next modules need - up to data classes.

Samples: `02-python-intro.zip` from the page of the course - one small program for every topic. Unzip it, and open the folder `02-python-intro` in VS Code.

Note:
The samples of this lecture need only Python itself: no packages, no web server.
Every "Sample:" line on the following slides names a file of the folder 02-python-intro. Start it during the lecture, and let the students change it.

---

## Installing Python

You have done this in the first lecture (*The course on your computer*). A reminder:

- Download Python from `python.org` (the page *Downloads*). The course needs **Python 3.12 or newer**.
- **Windows**: in the first window of the installer, tick *Add python.exe to PATH*.
- **macOS**: use the installer from `python.org`. The `python3` that comes with the developer tools of macOS may be older.
- Check the installation in a terminal:

```text
python --version
Python 3.13.16
```

- On macOS the command is `python3`. On Windows `py` works as well.

Note:
The terminal: on Windows PowerShell or the app Terminal, on macOS the app Terminal. It is also built into the editor - next slide.
PATH is the list of folders in which the system looks for programs. Without the tick, the command python is not found on Windows.
Any version from 3.12 on is fine; the number after the second dot changes with every bug-fix release.

---

## The editor: Visual Studio Code

- A program is a plain text file with the extension `.py`. Any text editor will do; we use **Visual Studio Code**, which is free.
- Install its extension **Python** (by Microsoft): colours for the code, completion, and warnings while we type.
- *File - Open Folder*: open the folder of the course.
- *View - Terminal*: a terminal inside the editor, already in the folder that is open.

![The window of Visual Studio Code: the files of the open folder on the left, the file 01_hello.py in the editor, below it the terminal with the command python 01_hello.py and its output, and the chosen Python in the status bar](images/python-vscode-window.svg)

Note:
A word processor such as Word is not suitable: it saves formatting, not plain text.
VS Code shows the chosen Python in the status bar at the bottom. If it is the wrong one: Ctrl+Shift+P, then "Python: Select Interpreter".
The keyboard shortcut for the terminal is Ctrl and the backtick key (on a US keyboard left of the key 1).

---

## The interactive prompt

The command `python` without a file name starts the **interactive prompt**. Every line is executed as soon as we press Enter:

```text
>>> 2 + 3
5
>>> 1250 * 1.2
1500.0
>>> "Hello" + " " + "world"
'Hello world'
>>> exit()
```

- `>>>` is the prompt: Python waits for the next line.
- The value of an expression is shown at once, without `print()`.
- A good place for short experiments. Nothing is saved: programs are written in files.

---

## The first program

The file `01_hello.py`:

```python
# A line that begins with # is a comment: Python skips it.
print("Hello, world!")
print("2 + 3 =", 2 + 3)
```

In the terminal, in the folder of the file, we type the first line; the program answers with the other two:

```text
python 01_hello.py
Hello, world!
2 + 3 = 5
```

- The interpreter reads the file and executes its statements from the top down, one per line.
- `print()` writes its values in the terminal, separated by spaces, and starts a new line.

Sample: `02-python-intro/01_hello.py`

Note:
The terminal of VS Code is already in the folder 02-python-intro, if that folder is open (File - Open Folder...).
"No such file or directory" means that the terminal is in another folder, or that the name is misspelled.
In VS Code a program can also be started with the triangle in the top right corner of the editor.

---

<!-- .slide: class="exercise" -->
## Exercise 1: your first program

1. Start the interactive prompt (`python`) and calculate how many minutes a week has: 7 days of 24 hours of 60 minutes. Leave the prompt with `exit()`.
2. In a folder of your own, create the file `hello_me.py`: a comment, and two lines with `print()` - your name, and the same calculation.
3. Start it in the terminal. With your name instead of Ana, it writes:

```text
python hello_me.py
Hello, I am Ana.
A week has 10080 minutes.
```

*About 5 minutes.*

<details><summary>Solution</summary>

```text
>>> 7 * 24 * 60
10080
```

```python
# my first program
print("Hello, I am Ana.")
print("A week has", 7 * 24 * 60, "minutes.")
```

- `print()` separates its values with spaces: the text, the number and the text again.
- The calculation is done when the line is executed; the file contains only the expression.

</details>

Note:
Typical problems: the terminal is not in the folder of the file ("No such file or directory"), the file was saved as hello_me.py.txt, or a quote is missing (SyntaxError). On macOS the command may be python3.

---

## Variables

```python
price = 1250
vat = price * 0.2
total = price + vat
print(total)                # 1500.0

price = 900                 # a new value - total does not change by itself
print(price, total)         # 900 1500.0
```

- A **variable** is a name for a value. The first assignment creates it.
- `=` means: calculate the right side, then give the result this name. It is not the "equals" of mathematics.
- A name consists of letters, digits and `_`, and does not begin with a digit. Upper and lower case differ: `Price` is another name.

Sample: `02-python-intro/02_variables.py`

Note:
The convention for names is lower_case_with_underscores: vat_rate, total_price.
The statements are executed in order: total was calculated with the old price, and keeps its value.

---

## Types of values

| Type | Values | Examples |
|---|---|---|
| `int` | whole numbers | `1250`, `-7`, `0` |
| `float` | numbers with a decimal point | `0.2`, `1500.0` |
| `str` | text - a *string* of characters | `"notebook"`, `'pen'` |
| `bool` | logical values | `True`, `False` |

- `type(x)` tells the type of a value: `type(1250)` is `<class 'int'>`.
- The type belongs to the value, not to the name.
- Decimal numbers are written with a **point**: `12.5`, never `12,5`.

Sample: `02-python-intro/02_variables.py`

---

## Arithmetic

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` `*` | addition, subtraction, multiplication | `17 * 5` | `85` |
| `/` | division - the result is always a `float` | `17 / 5` | `3.4` |
| `//` | integer division: the whole part | `17 // 5` | `3` |
| `%` | the remainder of the integer division | `17 % 5` | `2` |
| `**` | power | `2 ** 10` | `1024` |

- `*` and `/` are calculated before `+` and `-`. Parentheses change the order: `(17 - 5) * 2` is `24`.
- `round(3.14159, 2)` gives `3.14`.
- `count += 2` is a shorter way to write `count = count + 2`. The same works with `-=`, `*=` and `/=`.

Sample: `02-python-intro/02_variables.py`

---

## Texts and f-strings

```python
product = "notebook"
price = 1250
print("The " + product + " costs " + str(price) + " RSD")
print(f"The {product} costs {price} RSD")
print(f"With VAT: {price * 1.2:.2f} RSD")
print(len(product))
```

```text
The notebook costs 1250 RSD
The notebook costs 1250 RSD
With VAT: 1500.00 RSD
8
```

- A text is written between quotes, single or double. `+` joins two texts; `str()` makes a text out of a number.
- An **f-string** has `f` before the quote. Every `{expression}` in it is replaced by its value; `:.2f` shows two decimals.

Sample: `02-python-intro/02_variables.py`

---

## Asking the user: input()

```python
name = input("Your name: ")
quantity = int(input("How many notebooks? "))
price = float(input("Price of one notebook: "))

total = quantity * price
print(f"{name}, you pay {total:.2f} RSD.")
```

```text
Your name: Ana
How many notebooks? 3
Price of one notebook: 1250
Ana, you pay 3750.00 RSD.
```

- `input()` shows its text, waits until the user presses Enter, and gives back what was typed - **always as a text**.
- `int()` and `float()` turn a text into a number. `"3" + "3"` is `"33"`, but `3 + 3` is `6`.

Sample: `02-python-intro/03_input.py`

Note:
The comments of the sample file are left out on the slide.
Typing three instead of 3 stops the program with an error - a slide later in this lecture shows how to read the message.

---

<!-- .slide: class="exercise" -->
## Exercise 2: minutes into hours

Write `minutes.py`. It asks for a number of minutes, and writes them as hours and minutes, and as hours with two decimals:

```text
Minutes: 135
135 minutes = 2 h 15 min
That is 2.25 hours.
```

- Use `//` for the whole hours, and `%` for the minutes that are left.
- Try 59 and 600 as well. They give `0 h 59 min` and `0.98 hours`, `10 h 0 min` and `10.00 hours`.

*About 10 minutes.*

<details><summary>Solution</summary>

```python
minutes = int(input("Minutes: "))
hours = minutes // 60
rest = minutes % 60
print(f"{minutes} minutes = {hours} h {rest} min")
print(f"That is {minutes / 60:.2f} hours.")
```

- `input()` gives a text. Without `int()` the program stops at `//`: a text cannot be divided.
- `//` and `%` are the whole part and the remainder of the division by 60; `/` gives the hours with decimals.

</details>

Note:
Without int() the message is: TypeError: unsupported operand type(s) for //: 'str' and 'int'. A good moment to show that the last line of the message names the problem.

---

## Comparisons and logical values

```python
points = 77
print(points >= 51)                     # True
print(points == 100)                    # False   == compares, = assigns
print(points != 100)                    # True    != means "is not equal to"
print(points >= 51 and points <= 60)    # False   and: both must be true
print(points < 0 or points > 100)       # False   or: at least one must be true
print(not points >= 51)                 # False   not: the opposite
```

- The comparison operators are `==`, `!=`, `<`, `<=`, `>` and `>=`. The result is `True` or `False`.
- `and`, `or` and `not` combine conditions.

---

## Decisions: if, elif, else

<div class="columns"><div>

```python
points = int(input("Points (0-100): "))

if points < 0 or points > 100:
    print("The points must be between 0 and 100.")
elif points >= 91:
    print("Grade: 10")
elif points >= 81:
    print("Grade: 9")
    ...
else:
    print("Grade: 5 - the exam is not passed.")
```

</div><div>

![A flowchart of if - elif - else: the conditions are checked from the top; the first one that is True executes its block, and when all of them are False, the block of else is executed; all the paths meet after the if statement](images/python-if-flowchart.svg)

</div></div>

- The conditions are checked from the top. Only the block of the **first** true condition is executed.
- A line that ends with a colon opens a **block**: the lines below it, indented by 4 spaces. The indentation is a part of the language, not decoration.

Sample: `02-python-intro/04_if.py`

Note:
The sample has all the grades, from 10 down to 6, and the scale of the faculty: 51 points for a 6, 61 for a 7, and so on.
elif and else are optional. A forgotten colon or a wrong indentation is reported as an error before the program starts.

---

<!-- .slide: class="exercise" -->
## Exercise 3: the price of a ticket

Write `ticket.py`. It asks for the age of a visitor and writes the price of a ticket:

| Age | Ticket |
|---|---|
| under 7 | free |
| 7 to 17 | 300 RSD |
| 65 and more | 400 RSD |
| all the others | 600 RSD |

An age under 0 or over 120 gets the answer `That is not an age.`

```text
Age: 15
Ticket: 300 RSD
```

Check also 5, 30, 70 and -3. *About 10 minutes.*

<details><summary>Solution</summary>

```python
age = int(input("Age: "))

if age < 0 or age > 120:
    print("That is not an age.")
elif age < 7:
    print("Ticket: free")
elif age < 18:
    print("Ticket: 300 RSD")
elif age >= 65:
    print("Ticket: 400 RSD")
else:
    print("Ticket: 600 RSD")
```

- Only the block of the first true condition is executed. That is why `age < 7` is checked before `age < 18`: a child of 5 is younger than 18 too.

</details>

Note:
A frequent mistake: separate if statements instead of elif. Then the age 5 gets two or three lines (free, 300 RSD, and the else of the last if).

---

## Loops: while

```python
deposit = 1000.0    # euros
rate = 0.05         # 5 % interest a year

balance = deposit
years = 0
while balance < 2 * deposit:
    balance = balance * (1 + rate)
    years = years + 1
print(f"The deposit is doubled after {years} years: {balance:.2f} EUR")
```

```text
The deposit is doubled after 15 years: 2078.93 EUR
```

- `while` repeats its block as long as the condition is true. The condition is checked before every repetition.
- Something in the block must change the condition. Otherwise the loop never ends, and only Ctrl+C stops the program.

Sample: `02-python-intro/05_loops.py`

---

## A while loop, step by step

<div class="columns"><div>

![A flowchart of the while loop: as long as balance < 2 * deposit is True, the block is executed and the condition is checked again; when it is False, the program goes on after the loop](images/python-while-flowchart.svg)

</div><div>

| `years` | `balance` | `balance < 2 * deposit` |
|---|---|---|
| 0 | 1000.00 | `True` |
| 1 | 1050.00 | `True` |
| 2 | 1102.50 | `True` |
| ... | ... | ... |
| 14 | 1979.93 | `True` |
| 15 | 2078.93 | `False` |

</div></div>

- The condition is checked 16 times. 15 times it is `True`, and the block is executed; the 16th time it is `False`, and the program goes on after the loop.

---

## Loops: for and range

```python
balance = deposit
for year in range(1, 6):        # year takes the values 1, 2, 3, 4, 5
    balance = balance * (1 + rate)
    print(f"Year {year}: {balance:.2f} EUR")
```

```text
Year 1: 1050.00 EUR
Year 2: 1102.50 EUR
Year 3: 1157.62 EUR
Year 4: 1215.51 EUR
Year 5: 1276.28 EUR
```

- `for` gives the variable the values of a sequence, one after another, and executes the block for each of them.
- `range(1, 6)` counts from 1 up to 6 - the end is not included. `range(5)` gives 0, 1, 2, 3, 4.

Sample: `02-python-intro/05_loops.py`

Note:
Year 3: the value is exactly 1157.625. When a number is exactly halfway, Python rounds to the even digit: 1157.62. In the same way round(2.5) is 2.

---

<!-- .slide: class="exercise" -->
## Exercise 4: a multiplication table

Write `table.py`:

1. It asks for a number and writes its multiplication table, from 1 to 10, with `for` and `range`.
2. Then, with `while`, it adds 1 + 2 + 3 + ... until the sum is greater than 100, and writes how many numbers it took.

```text
Number: 7
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
14 numbers, the sum is 105
```

*About 10 minutes.*

<details><summary>Solution</summary>

```python
number = int(input("Number: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

total = 0
count = 0
while total <= 100:
    count = count + 1
    total = total + count
print(f"{count} numbers, the sum is {total}")
```

- `range(1, 11)` gives 1 to 10: the end is not included.
- The condition is checked before every repetition: after the 13th number the sum is 91, after the 14th it is 105, and the loop stops.

</details>

---

## Lists

```python
prices = [1250, 899, 2400, 650]

print(prices[0])        # 1250   the positions (indexes) start at 0
print(prices[-1])       # 650    the last element
print(len(prices))      # 4      the number of elements

prices.append(1100)     # a new element at the end
print(prices)           # [1250, 899, 2400, 650, 1100]
```

- A **list** keeps several values under one name, in a fixed order. It is written in square brackets.
- An element is reached by its index. An index that does not exist stops the program: `IndexError`.
- `prices[0] = 1300` gives an element a new value. A **slice** is a part of a list, as a new list: `prices[1:3]` is `[899, 2400]`, and `prices[:2]` the first two elements - the end is not included, as in `range`.

Sample: `02-python-intro/06_lists.py`

---

## Going through a list

```python
total = 0
for price in prices:                            # one element after another
    total = total + price
print("Total:", total)                          # Total: 6299
print("Average:", total / len(prices))          # Average: 1259.8

print(sum(prices), min(prices), max(prices))    # 6299 650 2400
print(sorted(prices))                           # [650, 899, 1100, 1250, 2400]
print(899 in prices)                            # True
```

![The loop takes the prices 1250, 899, 2400, 650 and 1100 one after another, and the total grows from 0 to 1250, 2149, 4549, 5199 and 6299](images/python-for-total.svg)

- `for` goes through the elements of a list. A variable collects the result - here the total.
- Python already has functions for the usual calculations: `sum`, `min`, `max`, `sorted`.
- `in` asks whether a value is in the list.

Sample: `02-python-intro/06_lists.py`

---

## Dictionaries

```python
price_list = {"notebook": 1250, "pen": 120, "backpack": 4500}

print(price_list["pen"])                # 120
price_list["calculator"] = 2300         # a new pair
price_list["pen"] = 150                 # a new value for an existing key
print("pen" in price_list)              # True

for name, price in price_list.items():
    print(name, price)                  # notebook 1250, then pen 150 ...
```

![The dictionary price_list: the keys notebook, pen, backpack and calculator, each with an arrow to its value; the value of pen was changed from 120 to 150, and the pair calculator: 2300 is new](images/python-dictionary.svg)

- A **dictionary** holds pairs *key: value*, in braces. A value is found by its key, not by its position.
- A key that does not exist stops the program: `KeyError`. Check it first with `in`.
- Data from the web (JSON) usually arrives as dictionaries and lists.

Sample: `02-python-intro/07_dictionaries.py`

---

<!-- .slide: class="exercise" -->
## Exercise 5: a week of temperatures

Write `week.py`, which begins with the list `temperatures = [12, 15, 9, 21, 18, 7, 14]`:

1. Write the average with one decimal (the format `:.1f`), the highest and the lowest temperature.
2. With `for` and `if`, count the days warmer than 15 degrees.
3. Make a dictionary of three countries and their capitals. Ask for a country, and write its capital - or say that you do not know it. Check with `in`.

```text
Average: 13.7
Highest: 21, lowest: 7
Warmer than 15: 2 days
Country: France
The capital of France is Paris.
```

*About 15 minutes.*

<details><summary>Solution</summary>

```python
temperatures = [12, 15, 9, 21, 18, 7, 14]
print(f"Average: {sum(temperatures) / len(temperatures):.1f}")
print(f"Highest: {max(temperatures)}, lowest: {min(temperatures)}")

warm = 0
for t in temperatures:
    if t > 15:
        warm = warm + 1
print(f"Warmer than 15: {warm} days")

capitals = {"Serbia": "Belgrade", "France": "Paris", "Italy": "Rome"}
country = input("Country: ")
if country in capitals:
    print(f"The capital of {country} is {capitals[country]}.")
else:
    print(f"I do not know the capital of {country}.")
```

- `warm` counts: it starts at 0 and grows by 1 for every warm day. Without the check with `in`, an unknown country gives a `KeyError`.

</details>

---

## Functions

```python
def price_with_vat(net_price, vat_rate=20):
    """Returns the price with the value added tax; the rate is given in percent."""
    return net_price * (1 + vat_rate / 100)


print(price_with_vat(1000))         # 1200.0 - vat_rate is left out, so it is 20
print(price_with_vat(1000, 10))     # 1100.0
```

- `def` defines a **function**: its name, its **parameters** in parentheses, and the indented body.
- The body is executed only when the function is **called**. The values in the call (the *arguments*) become the values of the parameters.
- `return` gives the result back to the place of the call. A parameter with a default value may be left out.

Sample: `02-python-intro/08_functions.py`

Note:
The text in triple quotes is a docstring: it says what the function does.
A function without return gives back the value None.

---

## A function call, step by step

![A call of price_with_vat: the arguments 1000 and 10 become the values of the parameters net_price and vat_rate, the body calculates 1100.0, and return gives it back to the place of the call, which becomes print(1100.0)](images/python-function-call.svg)

- The program waits at the call until the function returns. Then it goes on with the result, as if the call had been replaced by it.

---

## Why functions?

```python
def grade(points):
    """Returns the grade (5 to 10) for the points of an exam (0 to 100)."""
    if points >= 91:
        return 10       # return ends the function and gives the result back
    if points >= 81:
        return 9
    ...
    return 5


for points in [45, 58, 77, 93]:
    print(points, "points - grade", grade(points))
```

- A function is written once and called many times: here, four times in a loop.
- Its name says **what** it does. The caller does not need to know **how**.
- A long program becomes a set of small functions that can be read and tested one by one.

Sample: `02-python-intro/08_functions.py`

Note:
The output: 45 points - grade 5, 58 points - grade 6, 77 points - grade 8, 93 points - grade 10.
Compare with 04_if.py: the same scale, but now as a function that returns the grade instead of printing it.

---

<!-- .slide: class="exercise" -->
## Exercise 6: find the bug

This program should write `Area: 12`, but it writes `Area: None`:

```python
def area(width, height):
    result = width * height

print("Area:", area(3, 4))
```

1. Find the mistake, and correct it.
2. Add a function `perimeter(width, height)`, and write the perimeter of the same rectangle:

```text
Area: 12
Perimeter: 14
```

*About 10 minutes.*

<details><summary>Solution</summary>

```python
def area(width, height):
    return width * height


def perimeter(width, height):
    return 2 * (width + height)


print("Area:", area(3, 4))
print("Perimeter:", perimeter(3, 4))
```

- The function calculated the area, but did not give it back. Without `return` a call gives back `None` - the value that means "nothing".

</details>

Note:
Ask first: which value does the call area(3, 4) have? Many students expect 12, because the multiplication is in the function.

---

## Modules

```python
import math
import random
from datetime import date

import shop                         # the file shop.py in the same folder

print(math.sqrt(2))                 # 1.4142135623730951
print(random.randint(1, 6))         # a random whole number from 1 to 6
print(date.today())                 # 2026-10-03 - the date of today
print(shop.price_with_vat(1000))    # 1200.0
```

- A **module** is a file with Python code. `import` makes its functions available: `module.function`.
- The **standard library** comes with Python: `math`, `random`, `datetime`, `json` and many more.
- Our own file is a module too: `shop.py` holds the functions of a small shop.
- A folder of modules is a **package**. The web applications keep their modules in such folders: `from pages import incrementer` imports the module `pages/incrementer.py`.

Sample: `02-python-intro/09_modules.py`, `shop.py`

Note:
from datetime import date takes one name out of the module, so it is written without the name of the module: date.today().
Do not name your own file like a module of the standard library (random.py, math.py): import would find your file instead.

---

## When something goes wrong

Typing `three` instead of `3` in `03_input.py`:

![The error message - Traceback (most recent call last): File ".../02-python-intro/03_input.py", line 8, in <module>, quantity = int(input("How many notebooks? ")), ValueError: invalid literal for int() with base 10: 'three'. It is read from the bottom up: first what went wrong, then where it happened](images/python-traceback.svg)

- The program stops. Read the message **from the bottom up**.
- The last line names the error (`ValueError`) and its cause. The lines above it tell where it happened: the file and the line.
- Errors are normal while a program is written. The message says what to look at.

Note:
The real message also shows the comment of line 8. Python 3.12 adds a line of ^ characters under the part of the line that failed.

---

## Frequent errors

| Error | Typical cause | Example |
|---|---|---|
| `SyntaxError` | a missing colon, quote or parenthesis | `if points > 50` |
| `IndentationError` | a block that is not indented | `print()` below `if`, at the same level |
| `NameError` | a misspelled name, or a variable used before it exists | `prnt("Hi")` |
| `TypeError` | a value of the wrong type | `"Total: " + 15` |
| `ValueError` | a value that cannot be converted | `int("12,5")` |
| `IndexError`, `KeyError` | an index or a key that does not exist | `prices[10]`, `price_list["pencil"]` |

- A `SyntaxError` and an `IndentationError` are found before the program starts: nothing is executed.
- The others appear only when the faulty line is reached.

Note:
The messages, as Python writes them: SyntaxError: expected ':' / IndentationError: expected an indented block after 'if' statement on line 2 / NameError: name 'prnt' is not defined. Did you mean: 'print'? / TypeError: can only concatenate str (not "int") to str / ValueError: invalid literal for int() with base 10: '12,5' / IndexError: list index out of range / KeyError: 'pencil'

---

## Catching errors: try and except

<div class="columns"><div>

```python
text = input("A whole number: ")

try:
    number = int(text)
    print("Its square is", number * number)
except ValueError:
    print(f"'{text}' is not a whole number.")

print("The program goes on.")
```

```text
A whole number: abc
'abc' is not a whole number.
The program goes on.
```

</div><div>

![A flowchart of try - except: when int(text) raises a ValueError, the rest of the block try is skipped and the block except is executed; without an error the block except is skipped; in both cases the program goes on](images/python-try-except.svg)

</div></div>

- The block `try` is executed. If a statement in it raises a `ValueError`, the rest of the block is skipped, and the block `except` is executed instead.
- Without `try` - `except`, the error would stop the program.

Sample: `02-python-intro/10_errors.py`

---

<!-- .slide: class="exercise" -->
## Exercise 7: read the errors

Each of these three pieces stops a program. Before you run them, write down the name of the error that each one gives:

```python
print("Total: " + 15)                       # 1

prices = [1250, 899, 2400]
print(prices[3])                            # 2

quantity = int("12,5")                      # 3
```

1. Type them into the interactive prompt, one by one. In the prompt an error does not end the session.
2. Compare the messages with your answers, and correct every piece so that it works.

*About 10 minutes.*

<details><summary>Solution</summary>

```text
1. TypeError: can only concatenate str (not "int") to str
2. IndexError: list index out of range
3. ValueError: invalid literal for int() with base 10: '12,5'
```

```python
print("Total: " + str(15))      # or: print("Total:", 15)
print(prices[2])                # three elements have the indexes 0, 1 and 2 - or prices[-1]
quantity = float("12.5")        # a point, and float: 12.5 is not a whole number
```

</details>

---

## A complete program

```python
items = []      # every item is a dictionary: {"name": ..., "price": ...}

while True:
    command = input("\n[a]dd, [s]how, [q]uit: ").strip().lower()
    if command == "a":
        name = input("Name: ")
        price = read_price("Price: ")
        items.append({"name": name, "price": price})
    elif command == "s":
        show(items)
    elif command == "q":
        print("Goodbye.")
        break
    else:
        print("Unknown command.")
```

- A shopping list: everything so far in one program.
- `while True` repeats forever; `break` leaves the loop. `read_price` and `show` are functions written above, in the same file.

Sample: `02-python-intro/11_shopping_list.py`

Note:
read_price asks again until the user types a number (try - except inside a loop). show prints the items and the total.
strip() removes the spaces at both ends of a text, lower() makes its letters small - methods of a text, called with a dot.
Demonstration: add two items, type 12,5 as a price, show the list, type an unknown command, quit.

---

## The shopping list at work

<div class="columns"><div>

![A session of 11_shopping_list.py in the terminal: two items are added, the price 12,5 is refused and typed again as 12.5, the list is shown with the total 1262.50, and q ends the program](images/python-shopping-list-terminal.png)

</div><div>

- `a` adds an item: a name and a price.
- `12,5` is not a number: `read_price` says so and asks again - `try` - `except` inside a loop.
- `s` shows the items and the total, in columns: the formats `:15` and `:10.2f` of the f-strings.
- `q` ends the loop with `break`, and the program with it.

</div></div>

---

## Python for the web applications

The basics are enough for programs like the shopping list. The web applications of the next modules use a few more pieces of the language:

- **global variables**, which keep a value between the calls of the functions;
- **type hints**, which say the type that a value is meant to have;
- lists passed to functions, **tables** (lists of lists) and **tuples**;
- **data classes**: records with named fields, also read from a JSON file.

Samples: `02-python-intro/12_global.py` to `17_from_json.py`, in the order of the slides.

---

## Local and global variables

```python
vat_rate = 20                         # global: assigned outside of all functions


def price_with_vat(price):
    vat = price * vat_rate / 100      # price and vat are local; vat_rate is only read
    return price + vat


print(price_with_vat(500))            # 600.0
print(vat_rate)                       # 20
print(vat)                            # NameError: name 'vat' is not defined
```

- A variable that is assigned inside a function is **local**, and so are the parameters. It is created when the function is called and disappears when the function returns.
- A variable that is assigned outside of all functions is **global**. It exists as long as the program runs, and every function of the file can read it.
- Two functions can use the same local name: each of them has its own variable.

Sample: `02-python-intro/12_global.py`

---

## Local variables live only during the call

![The global variable vat_rate = 20 exists the whole time; the local variables price = 500 and vat = 100.0 exist only during the call price_with_vat(500); after the call they are gone, and print(vat) gives a NameError](images/python-local-global.svg)

- Every call creates its local variables anew, and the return removes them. The global `vat_rate` stays as long as the program runs.

---

## The statement global

```python
current_count = 42                    # a global variable keeps the state of the program


def increment_count():
    global current_count              # the assignment below changes the global variable
    current_count = current_count + 1


increment_count()
increment_count()
print(current_count)                  # 44
```

- An assignment inside a function creates a local variable - unless the name is declared with `global`. Without that line, this function stops with an `UnboundLocalError`.
- What has to survive between two calls of the functions is kept in a global variable. The web applications of the next module remember a value between two clicks in the same way.

Sample: `02-python-intro/12_global.py`

Note:
In 12_global.py the function show_count() only reads current_count, so it needs no global statement; increment_count() assigns to it, so it does. The state is kept in the memory of the running program: it is lost when the program ends. Later in the course the data moves to a database.
A quiet mistake worth showing: a function reset_count() that sets current_count = 0 without global gives no error, but the count is not reset - the assignment creates a local variable, which disappears when the function returns.

---

## Type hints

```python
quantity: int = 3                 # a hint: "quantity is meant to be a whole number"
unit_price: float = 250.0


def total_price(unit_price: float, quantity: int) -> float:
    return unit_price * quantity


print(total_price(250.0, 3))      # 750.0
quantity = "three"                # no error: the hints are not checked
```

- A **type hint** tells which type we expect: `name: type` for a variable or for a parameter of a function, `-> type` for the result of a function.
- Python does not check the hints when the program runs. They are documentation for the reader, and editors use them to warn about mistakes.
- Libraries can read them: a data class takes its fields from the hints (later in this lecture), and FastAPI converts the values of a form by them (module 03).

Sample: `02-python-intro/13_type_hints.py`

Note:
Two hints of the next samples need a word of explanation: `list[float]` is a list of numbers, and `Actor | None` is an actor or None.

---

## Lists as arguments of functions

```python
def average(arr: list[float]) -> float:
    r = 0
    for x in arr:
        r += x
    return r / len(arr)


marks = [9.7, 9.4, 9.6, 9.9]
print(average(marks))                    # 9.65
print(average([120, 80, 200, 150]))      # 137.5
```

- A list is passed to a function like any other value; its hint is `list[float]`.
- The function gets the list itself, not a copy: if it changes an element, the caller sees the change.
- Python already has `sum()`: `sum(marks) / len(marks)` gives the same. The loop shows what such a function does inside.

Sample: `02-python-intro/14_lists_and_tables.py`

---

## A list of lists: a table

```python
sales = [
    [120, 135, 150],        # row 0: the first shop in January, February and March
    [80, 95, 70],           # row 1: the second shop
    [200, 210, 190],        # row 2: the third shop
]

print(sales[1])             # [80, 95, 70]   a whole row
print(sales[1][2])          # 70             row 1, column 2
print(len(sales))           # 3              the number of rows

total = 0
for row in sales:           # a loop inside a loop goes through all the cells
    for value in row:
        total += value
print(total)                # 1250
```

<div class="columns"><div>

- The elements of a list can be lists themselves. A list of rows is a **table**.
- Two indexes lead to one cell: first the row, then the column.

</div><div>

![The list sales as a table of 3 rows and 3 columns: sales[1] is the whole row 80, 95, 70, and sales[1][2] is the cell in row 1, column 2 - the value 70](images/python-list-of-lists.svg)

</div></div>

---

<!-- .slide: class="exercise" -->
## Exercise 8: the totals of a table

Write `totals.py`, which begins with the list `sales` of the previous slide:

1. A function `row_totals(table)` returns a list with the sum of every row: the total of every shop.
2. A function `column_totals(table)` returns a list with the sum of every column: the total of every month.
3. Write the number of the best shop, and its total. The shops are numbered from 1.

```text
[405, 245, 600]
[400, 440, 410]
The best shop: 3 (600)
```

*About 15 minutes.*

<details><summary>Solution</summary>

```python
def row_totals(table):
    result = []
    for row in table:
        result.append(sum(row))
    return result

def column_totals(table):
    result = [0] * len(table[0])        # [0, 0, 0]: one total for every column
    for row in table:
        for i in range(len(row)):
            result[i] += row[i]
    return result

totals = row_totals(sales)
print(totals)
print(column_totals(sales))

best = 0                                # the index of the best shop so far
for i in range(len(totals)):
    if totals[i] > totals[best]:
        best = i
print(f"The best shop: {best + 1} ({totals[best]})")
```

</details>

---

## Tuples

```python
product = ("notebook", 1250.0)             # a tuple: values in parentheses, with commas
print(product[0])                          # notebook
name, price = product                      # unpacking: one name for every element


def min_max(arr):
    return min(arr), max(arr)              # two results, given back as one tuple


lowest, highest = min_max([24, 48, 96])
print(lowest, highest)                     # 24 96
```

- A **tuple** is a sequence like a list, but it is immutable: its elements cannot be replaced, added or removed.
- It is used for a few values that belong together, and for functions with more than one result.
- `items()` of a dictionary gives its pairs as tuples (key, value): `for name, price in price_list.items()` unpacks each of them.

Sample: `02-python-intro/15_tuples.py`

---

<!-- .slide: class="exercise" -->
## Exercise 9: the stock

Write `stock.py`, which begins with a dictionary and a list of tuples (product, quantity):

```python
stock = {"notebook": 12, "pen": 0, "backpack": 3}
orders = [("pen", 2), ("notebook", 5), ("ruler", 1), ("backpack", 4)]
```

Go through the orders and write one line for each. Change the stock only when the order can be fulfilled. At the end, write the dictionary.

```text
pen: not in stock
notebook: 5 sold, 7 left
ruler: unknown product
backpack: only 3 left
{'notebook': 7, 'pen': 0, 'backpack': 3}
```

*About 10 minutes.*

<details><summary>Solution</summary>

```python
for product, quantity in orders:
    if product not in stock:
        print(f"{product}: unknown product")
    elif stock[product] == 0:
        print(f"{product}: not in stock")
    elif quantity > stock[product]:
        print(f"{product}: only {stock[product]} left")
    else:
        stock[product] -= quantity
        print(f"{product}: {quantity} sold, {stock[product]} left")
print(stock)
```

- `for product, quantity in orders` unpacks every tuple. `not in` checks first, so `stock["ruler"]` never gives a `KeyError`.

</details>

---

## Data classes: a record with named fields

```python
from dataclasses import dataclass


@dataclass
class Actor:
    first_name: str
    last_name: str
    imdb_mark: float = 0.0
```

- A dictionary accepts any key - and a mistyped key is noticed only later, somewhere else in the program. A **data class** says once which fields every record of one kind has, and of which type.
- `@dataclass` written above `class Actor:` makes a new type, `Actor`, from the list of fields. By convention its name begins with a capital letter.
- A field is written like a variable with a type hint. A default value makes the field optional.

Sample: `02-python-intro/16_data_classes.py`

Note:
A class can hold more than fields - functions of its own (methods), and rules for its values. This course needs only data classes: a class that describes data.

---

## Objects of a data class

```python
star = Actor("John", "Goodman", 9.7)                                    # in the order of the fields
other = Actor(last_name="De Niro", first_name="Robert", imdb_mark=9.4)  # by name, in any order

print(other.first_name)                        # Robert    a field is read with a dot ...
other.imdb_mark = 9.5                          # ... and changed
print(other)                                   # Actor(first_name='Robert', last_name='De Niro', imdb_mark=9.5)
print(star == Actor("John", "Goodman", 9.7))   # True      the fields are compared
```

- `Actor(...)` is called like a function. It makes an **object** of the class: one actor, with its own values.
- A field of an object is reached with a dot. The templates of the web applications use the same dot: `{{ actor.first_name }}`.
- A wrong name is an error at once: `Actor(frist_name="Kevin")` gives a `TypeError`, `star.frist_name` an `AttributeError`.

Sample: `02-python-intro/16_data_classes.py`

Note:
The whole messages: TypeError: Actor.__init__() got an unexpected keyword argument 'frist_name', and AttributeError: 'Actor' object has no attribute 'frist_name'. __init__ is the function that makes a new object; @dataclass writes it for us.
Arguments given by name (keyword arguments) work in the call of every function: price_with_vat(1000, vat_rate=10).

---

## A list of objects

```python
film_crew = [
    Actor("John", "Goodman", 9.7),
    Actor("Robert", "De Niro", 9.4),
    Actor("Kevin", "Spacey", 9.6),
    Actor("Franco", "Nero", 9.9),
]

total = 0
for actor in film_crew:
    total += actor.imdb_mark                   # a field of every object of the list
print(f"The average: {total / len(film_crew):.2f}")      # The average: 9.65


def find_actor(actors: list[Actor], last_name: str) -> Actor | None:
    for actor in actors:
        if actor.last_name == last_name:
            return actor
    return None                                # there is no such actor
```

- A list holds objects like any other values. A loop goes through them, and reads their fields.
- A function that looks for an object returns it, or `None`: its hint is `Actor | None`.

Sample: `02-python-intro/16_data_classes.py`

---

## From JSON to objects

```python
@dataclass
class WeatherForecast:
    date: datetime.date
    temperature_c: int
    summary: str


forecasts = []
for item in json.loads(text):              # item is a dictionary
    forecast = WeatherForecast(
        date=datetime.date.fromisoformat(item["date"]),    # the text "2026-10-05" becomes a date
        temperature_c=item["temperature_c"],
        summary=item["summary"],
    )
    forecasts.append(forecast)
print(forecasts[0])     # WeatherForecast(date=datetime.date(2026, 10, 5), temperature_c=1, summary='Freezing')
```

- `json.loads` gives a list of dictionaries. The loop makes an object of the data class from each of them.
- The actors application of module 04 reads its actors from a JSON file in the same way.

Sample: `02-python-intro/17_from_json.py`, `sample-data/weather.json`

Note:
text is the content of the file: (Path(__file__).parent / "sample-data" / "weather.json").read_text(encoding="utf-8") - the file in the folder of the program.

---

## Objects that we use

- Every value in Python is an object. A text is an object of the class `str`, a list an object of the class `list`.
- `text.strip()`, `prices.append(1100)` and `price_list.items()` call **methods**: functions that belong to an object, called with a dot.
- The libraries of the next modules give us objects as well: the application `app` of FastAPI, a request, a connection to a database. We use them with the dot - and the only classes we write ourselves are data classes.

---

<!-- .slide: class="exercise" -->
## Exercise 10: films on a shelf

Write `films.py`:

1. A data class `Film` with the fields `title`, `year` and `minutes`.
2. A list of four films: *Fargo* (1996, 98 minutes), *Amélie* (2001, 122), *Heat* (1995, 170), *Delicatessen* (1991, 99).
3. Write every film made after 1995. Then write the longest film: a function `longest(films)` returns it.

```text
Fargo (1996)
Amélie (2001)
The longest: Heat (170 minutes)
```

*About 10 minutes.*

<details><summary>Solution</summary>

```python
from dataclasses import dataclass


@dataclass
class Film:
    title: str
    year: int
    minutes: int


def longest(films: list[Film]) -> Film:
    result = films[0]
    for film in films:
        if film.minutes > result.minutes:
            result = film
    return result


films = [
    Film("Fargo", 1996, 98),
    Film("Amélie", 2001, 122),
    Film("Heat", 1995, 170),
    Film("Delicatessen", 1991, 99),
]
for film in films:
    if film.year > 1995:
        print(f"{film.title} ({film.year})")
best = longest(films)
print(f"The longest: {best.title} ({best.minutes} minutes)")
```

</details>

---

## Packages

```text
python -m pip install -r requirements.txt
```

- A **package** is a library that does not come with Python: FastAPI, Jinja2, Uvicorn ... `pip` installs packages from the Python Package Index.
- `requirements.txt` names the packages of a module; pip installs their newest versions - into Python itself, once for the whole course.
- After that every program on the computer can `import` them, like the modules of the standard library.

![pip installs packages such as FastAPI, Jinja2 and Uvicorn from the Python Package Index into Python on our computer, once; requirements.txt says which packages, and every program uses them](images/python-packages.svg)

Note:
The command is typed in the folder of a module, where requirements.txt is. The programs of this module need no packages; the server of the samples of module 01 and the web applications from module 03 on do.
The students did this in the first lecture (The course on your computer); this slide explains what it means. The README of the course repeats it.
python -m pip, not only pip: so the packages surely go into the same Python that the command python starts.

---

## Python in the rest of the course

- **Module 03**: web applications with **FastAPI**. A Python function answers a request from the browser, and a dictionary carries the values into an HTML template. What an application remembers is kept in global variables.
- **Module 04** builds one application step by step: its actors are objects of a data class, read from a JSON file. **Modules 05 and 06** add a database to it.

Everything in those modules is built from the pieces of this lecture: variables, decisions, loops, lists, dictionaries, functions, modules - and data classes.

---

## Summary

- A Python program is a text file with the extension `.py`, started with `python file.py`. The interactive prompt is for short experiments.
- A **variable** is a name for a value. The basic types: `int`, `float`, `str`, `bool`.
- `input()` reads a text; `int()` and `float()` turn it into a number.
- `if` - `elif` - `else` decides, `while` and `for` repeat. A block is marked by its **indentation**.
- **Lists** keep values in order, **dictionaries** find a value by its key. A list of lists is a table; a **tuple** keeps a few values that belong together.
- **Functions** give a piece of a program a name; **modules** keep functions in files. A function changes a **global variable** only with `global`.
- An error message is read from the bottom up; `try` - `except` catches an error.
- A **data class** describes a record with named fields. `Actor(...)` makes an object, and a dot reaches its fields: `actor.first_name`.

Next: web applications with FastAPI.

---

<!-- .slide: class="exercise" -->
## Assignment: the results of an exam

Write `exam_results.py`, a program that collects the results of an exam:

1. It asks for the name and the points of every student. An empty name (just Enter) ends the input.
2. Points are a whole number from 0 to 100. For anything else the program says so and asks again: a function `read_points`, with `try` - `except` inside a loop.
3. A function `grade(points)` returns the grade: 51 points for a 6, 61 for a 7 ... 91 for a 10, less than 51 is a 5.
4. At the end: a table with the name, the points and the grade of every student, how many passed, the average of the points with one decimal, and the best student. Without any student: `No results.`

*About 40 minutes.* An example run is on the next slide.
The solution: [exercises/02-01-python-intro](https://github.com/kartelj/ekof_dss/tree/main/exercises/02-01-python-intro)

---

<!-- .slide: class="exercise" -->
## Assignment: an example run

<div class="columns"><div>

```text
Name: Ana
Points: 93
Name: Marko
Points: abc
Points are a whole number from 0 to 100.
Points: 47
Name: Ivana
Points: 78
Name:
```

</div><div>

```text
Ana                93    10
Marko              47     5
Ivana              78     8
Passed: 2 of 3
Average: 72.7 points
Best: Ana (93 points)
```

</div></div>

- The user types the names and the points; the empty name after Ivana ends the input.
- The columns of the table come from the widths of the f-strings, as in the shopping list: `{name:15}` and `{points:5}`.
- Build it step by step: first the input loop and a list of dictionaries, then the functions, then the table.

Note:
A possible extension for fast students: a second table, sorted by points (sorted() with a key is not yet known - they can count the grades instead: how many 10s, 9s ...).
Another one, with the second part of the lecture: every result as an object of a data class Result (name, points) instead of a dictionary.

---

# Thanks for your attention!
