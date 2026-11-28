# 02 - Python: procedural programming

Small programs for the terminal, in the order of the lecture *Python: procedural programming*
(`presentations/02-02-python-procedural.md`). They go deeper into the language than the programs of
`02-python-intro`, and they need only Python itself - no packages, no web server.

Open this folder in Visual Studio Code (*File - Open Folder...*) and its terminal (*Terminal - New Terminal*),
and start a program by its name:

```text
python 06_loops.py
```

On some systems the command is `python3` (macOS, Linux) or `py` (Windows) instead of `python`.

| Program | Topic |
|---|---|
| `01_statements.py` | statements and blocks, comments, a long statement in parentheses, names |
| `02_numbers.py` | variables and types; `int`, `float` and `Decimal`; arithmetic, comparison and logical operators |
| `03_texts.py` | strings, f-strings with formats, methods of a text, `int()`, `float()` and `str()` |
| `04_convert.py` | a text that is not a number: the `ValueError`, and how to read the message |
| `05_branching.py` | `if` - `elif` - `else`, the conditional expression, `match`: the area of a shape |
| `06_loops.py` | the factorial with `while`, with `while True` and `break`, and with `for`; `continue` |
| `07_functions.py` | functions, `return`, default values and keyword arguments |
| `08_global.py` | local and global variables; a counter kept between the calls of the functions (`global`) |
| `09_guessing.py` | a guessing game built from small functions, with the module `random` |
| `10_modules.py` | modules and packages: the package `helpers`, imported in three ways |
| `11_lists.py` | lists: indexes, slices, changes, loops, a list as an argument, a list of lists |
| `12_tuples_dictionaries.py` | tuples, dictionaries, and the data of `sample-data/weather.json` |
| `13_data_classes.py` | data classes: a record with named fields, its objects, a list of objects |
| `14_from_json.py` | from JSON to objects: the weather forecasts as objects of a data class |

The programs `04`, `05`, `06`, `08` and `09` ask the user for input - type the answer and press Enter.
`08_global.py` runs until you type `q`.

The folder `helpers` is a **package**: the modules `list_helper.py` and `mathematics.py`, used by `10_modules.py`
and `11_lists.py`.
