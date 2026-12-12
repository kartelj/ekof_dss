# Introduction to databases and SQL

Developing Software Solutions

---

## Where does the data live?

> In lecture 03 the shopping list is a variable. When the program restarts, every new item is gone.

- A program keeps its variables in memory, and only while it runs. Data that has to last is written into a **database**.
- A program talks to a database in **SQL**, the language of databases: *give me these rows*, *add this row* ...
- We use **SQLite**: a whole database is one file, and Python has SQLite built in. There is nothing to install.

Note:
Other well-known databases - PostgreSQL, MySQL, SQL Server, Oracle - are servers, to which many programs connect over the network. The SQL of this lecture works in all of them, with small differences.
This lecture shows only what a web application with a database needs: the project of the course.

---

## What we will build: the shopping list, with a database

> The shopping list of lecture 03 once more. Now its items are in a database: the file `shopping.db`.

<div class="columns"><div>

- **Step 01**: the table `item`. We make the database, try SQL by hand, and then the application uses it.
- **Step 02**: a second table, `category`. Every item belongs to a category.
- All the code is on the slides, as in lecture 03: above it stands the name of the file, and what to do.
- The application after both steps is also in `05-python-db-sqlite.zip`, from the page of the course.

</div><div>

![The shopping list in the browser: six items, each with its category in parentheses, the total 8410 RSD, the budget, and the form for a new item with a drop-down list of the categories](images/db-categories.png)

</div></div>

Note:
The pages are those of lecture 03: the list, the budget, a page for every item, adding, clearing.

---

## The beginning: a copy of the shopping list

> We continue with the application of lecture 03, in a copy of its folder.

1. Copy the folder `shopping-list` of lecture 03, and call the copy `shopping-list-db`. Open it in the terminal: `cd shopping-list-db`. (You do not have it? Take the folder `shopping-list/08-add-post` of `03-python-fastapi.zip`.)
2. It gets three new files:

```text
shopping-list-db/
    tables.sql             new: the tables and the first rows, in SQL
    create_database.py     new: makes the database
    database.py            new: main.py uses it to read and to change the database
    shopping.db            the database - create_database.py will make it
    main.py                changed: it uses the database instead of the list
    templates/             nearly the same
    static/                the same
```

Note:
If another application is still running in a terminal, stop it with Ctrl+C: only one can use the port 8000.

---

## A database holds tables

> A table is like our list of dictionaries, in which every dictionary has the same keys.

<div class="columns"><div>

The table `item`:

| item_id | name | price |
|---|---|---|
| 1 | notebook | 1250 |
| 2 | pen | 120 |
| 3 | backpack | 4500 |
| 4 | milk | 150 |
| 5 | bread | 90 |
| 6 | lamp | 2300 |

</div><div>

- A **row** is one item. A **column** is one kind of value, like a key of the dictionary.
- Every column has a **type**: `INTEGER` is a whole number, `TEXT` is a text.
- `item_id` is the **primary key**: the number of the row. No two rows have the same one. The database gives it to every new row: 1, 2, 3 ...

</div></div>

Note:
In lecture 03 the number of an item was its position in the list, and it would change when an item is removed. A primary key never changes: milk has the key 4 as long as it exists.

---

## Step 01: the table `item`, in SQL

> First we make the table, and put the first rows into it. The SQL is in a file of its own.

**`tables.sql`** - the whole file

```sql
DROP TABLE IF EXISTS item;

CREATE TABLE item (
    item_id  INTEGER PRIMARY KEY,
    name     TEXT,
    price    INTEGER
);

INSERT INTO item (name, price) VALUES ('notebook', 1250);
INSERT INTO item (name, price) VALUES ('pen', 120);
INSERT INTO item (name, price) VALUES ('backpack', 4500);
INSERT INTO item (name, price) VALUES ('milk', 150);
INSERT INTO item (name, price) VALUES ('bread', 90);
INSERT INTO item (name, price) VALUES ('lamp', 2300);
```

- `CREATE TABLE`: the name of the table, and then its columns with their types.
- `INSERT INTO`: one new row. A text is in **single quotes**, a number is without them.
- `DROP TABLE IF EXISTS` removes the old table: the file can be executed again.

Note:
INSERT INTO names the columns, and then gives their values in the same order. It does not mention item_id: the database gives the numbers 1, 2, 3 ...
Every statement ends with a semicolon. Capital letters for the words of SQL are a custom, not a rule.
A quote inside a text is written twice: 'Miller''s Crossing'.
Other types: REAL for a decimal number. There is no type for dates in SQLite: a date is a TEXT in the form '2026-12-05', and such texts sort in the order of time.

---

## Making the database

> A small program executes `tables.sql`. We copy it once, and from then on only run it.

**`create_database.py`** - the whole file

```python
import sqlite3
from pathlib import Path

FOLDER = Path(__file__).parent  # the folder of this file

sql = (FOLDER / "tables.sql").read_text(encoding="utf-8")
connection = sqlite3.connect(FOLDER / "shopping.db")
connection.executescript(sql)
connection.close()
print("The database is ready.")
```

In the terminal:

```bash
python create_database.py
```

- It makes the file `shopping.db`, next to `main.py`: the database.
- Run it again after every change of `tables.sql`, or when you want the first data back.

Note:
read_text reads the whole file tables.sql into one text. executescript executes all the statements of that text.
All the changes that were made in the meantime are lost when it is run again: the tables are removed, and made anew.

---

## The console: SQL by hand

> Before the application uses the database, we try SQL by hand - in the console of SQLite, which Python has built in.

```bash
python -m sqlite3 shopping.db
```

```text
sqlite> SELECT * FROM item;
(1, 'notebook', 1250)
(2, 'pen', 120)
(3, 'backpack', 4500)
(4, 'milk', 150)
(5, 'bread', 90)
(6, 'lamp', 2300)
sqlite> .quit
```

- After `sqlite>` we type a statement, with `;` at the end. Every row of the answer is printed in parentheses.
- `SELECT * FROM item;` means: all the columns (`*`) of all the rows of the table `item`.
- `.quit` ends the console.

Note:
The console is started in the folder shopping-list-db. "no such table: item" means: the folder is wrong, or create_database.py was not run.
Without the semicolon the console waits for the rest of the statement (the prompt ...). Type ; and press Enter.
On macOS the command is python3 -m sqlite3 shopping.db.
A graphical tool, for example the extension SQLite Viewer of VS Code, shows the tables as tables.

---

## SELECT and WHERE: reading

> `SELECT` asks for rows. It changes nothing. Copy the statements into the console, one by one.

<div class="columns"><div>

```sql
SELECT name, price FROM item WHERE price >= 1000;
```

```sql
SELECT name, price FROM item WHERE name = 'milk';
```

```sql
SELECT name FROM item WHERE price > 100 AND price < 1000;
```

</div><div>

```text
('notebook', 1250)
('backpack', 4500)
('lamp', 2300)

('milk', 150)

('pen',)
('milk',)
```

</div></div>

- After `SELECT` come the columns, after `FROM` the table. `WHERE` chooses the rows that fulfil a condition.
- Conditions: `=`, `<>` (not equal), `<`, `>`, `<=`, `>=`. They are joined with `AND` and `OR`.

Note:
The three answers are on the right, separated by an empty line.
A row with one value is printed with a comma: ('pen',).
In SQL "equal" is one sign =, in Python two.
A search for a part of a text: SELECT name FROM item WHERE name LIKE 'b%'; gives the names that begin with b, '%a%' the names that contain an a.

---

## ORDER BY, COUNT and SUM

> The rows can be sorted, counted and summed.

<div class="columns"><div>

```sql
SELECT name, price FROM item ORDER BY price;
```

```sql
SELECT name, price FROM item ORDER BY price DESC;
```

```sql
SELECT COUNT(*), SUM(price) FROM item;
```

</div><div>

```text
('bread', 90)
('pen', 120)
('milk', 150)        ... three more rows

('backpack', 4500)
('lamp', 2300)
('notebook', 1250)   ... three more rows

(6, 8410)
```

</div></div>

- `ORDER BY price` sorts from the smallest price, `ORDER BY price DESC` from the largest.
- `COUNT(*)` is the number of the rows, `SUM(price)` the sum of the prices: one row for the whole table.
- With `WHERE` only the chosen rows are sorted, counted and summed. It stands before `ORDER BY`.

Note:
There are also AVG (the average), MIN and MAX.
In lecture 03 the total is a loop in Python. Both ways are good; the application keeps its loop.

---

<!-- .slide: class="exercise" -->
## Exercise 1: queries

<div class="columns steps"><div>

In the console (`python -m sqlite3 shopping.db`, in the folder `shopping-list-db`) write one `SELECT` for every question:

1. The names and the prices of the items cheaper than 200 RSD.
2. The names of all the items, in alphabetical order.
3. The whole row of the item with the key 4 (`item_id`).
4. How many items cost 1000 RSD or more?

Start from the statements of the two previous slides, and change them.

</div><div>

The answers:

```text
1.  ('pen', 120)
    ('milk', 150)
    ('bread', 90)

2.  ('backpack',)
    ('bread',)
    ('lamp',)
    ('milk',)
    ('notebook',)
    ('pen',)

3.  (4, 'milk', 150)

4.  (3,)
```

</div></div>

<details><summary>Solution</summary>

```sql
SELECT name, price FROM item WHERE price < 200;
SELECT name FROM item ORDER BY name;
SELECT * FROM item WHERE item_id = 4;
SELECT COUNT(*) FROM item WHERE price >= 1000;
```

</details>

Note:
About 10 minutes.

---

## INSERT, UPDATE and DELETE: changing

> Three statements change the table. After each of them, look at the table with `SELECT * FROM item;`

```sql
INSERT INTO item (name, price) VALUES ('tea', 300);
```

```sql
UPDATE item SET price = 350 WHERE item_id = 7;
```

```sql
DELETE FROM item WHERE item_id = 7;
```

- `INSERT` adds a row. The database gives it the next key: the tea gets 7.
- `UPDATE` writes new values into the rows that `WHERE` chooses. `DELETE` removes those rows.
- **Without `WHERE`, all the rows**: `DELETE FROM item;` empties the whole table.
- There is no undo. But `python create_database.py` makes the first data again.

Note:
In the console a change is saved at once.
SET can change several columns: UPDATE item SET name = 'green tea', price = 350 WHERE item_id = 7;

---

<!-- .slide: class="exercise" -->
## Exercise 2: changes

<div class="columns steps"><div>

In the console, one statement for every step:

1. Add an item: a ball of 1800 RSD.
2. The ball is on sale: its price becomes 1500 RSD.
3. Remove all the items cheaper than 100 RSD.
4. Show the whole table. Compare it with the one on the right.

Then leave the console with `.quit`, and bring the first data back:

```bash
python create_database.py
```

</div><div>

The table after step 3:

```text
(1, 'notebook', 1250)
(2, 'pen', 120)
(3, 'backpack', 4500)
(4, 'milk', 150)
(6, 'lamp', 2300)
(7, 'ball', 1500)
```

The bread, with the key 5, is gone. The other keys have not changed.

</div></div>

<details><summary>Solution</summary>

```sql
INSERT INTO item (name, price) VALUES ('ball', 1800);
UPDATE item SET price = 1500 WHERE name = 'ball';
DELETE FROM item WHERE price < 100;
SELECT * FROM item;
```

</details>

Note:
About 10 minutes.
The ball has the key 7 if the tea of the previous slide was deleted; otherwise 8.
UPDATE ... WHERE item_id = 7 is the same here.

---

## The application talks to the database

> The application sends the same SQL as the console - from Python.

![The complete system: the browser shows the pages to a person and talks HTML over HTTP with the web application at localhost:8000 - its pages and the module database.py, one program started with python main.py. The web application sends SQL, with the module sqlite3, to the database: the SQLite file shopping.db.](images/complete-system.svg)

- The browser talks only to the application, and only the application talks to the database.

---

<!-- .slide: class="listing" -->
## `database.py`: two functions

**`database.py`** - the whole file. `main.py` will use its functions: `query` for reading, `change` for changing

```python
import sqlite3
from pathlib import Path

DATABASE_FILE = Path(__file__).parent / "shopping.db"


def query(sql, parameters=[]):
    """For SELECT: returns the list of the rows."""
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row  # a row is used like a dictionary: row["name"]
    rows = connection.execute(sql, parameters).fetchall()
    connection.close()
    return rows


def change(sql, parameters=[]):
    """For INSERT, UPDATE and DELETE: makes the change, and saves it."""
    connection = sqlite3.connect(DATABASE_FILE)
    connection.execute(sql, parameters)
    connection.commit()
    connection.close()
```

- `connect` opens the file, `execute` sends the SQL, `close` closes the file.
- `fetchall()` takes all the rows of the answer. `commit()` saves the change.

Note:
The parameters are the values for the question marks in the SQL: the slide after the next one.
Without the line with row_factory, a row would be used by positions: row[1] instead of row["name"].
A file that is called database.py is the module database: main.py imports it, as import random in module 02.

---

## The page shows the table

> In the function `index` **one new line** is enough: the items come from the table.

**`main.py`** - replace the line `from fastapi.templating import Jinja2Templates`

```python
from fastapi.templating import Jinja2Templates

import database
```

**`main.py`** - add below the line `def index(request: Request, budget: str = ""):`

```python
    items = database.query("SELECT * FROM item ORDER BY item_id")
```

**`templates/index.html`** - replace the line `<a href="/items/{{ loop.index0 }}">...`

```html
        <a href="/items/{{ item.item_id }}">{{ item.name }}</a>: {{ item.price }} RSD
```

- The answer is a list of rows, and a row is used like a dictionary: `item["price"]`, `{{ item.name }}`. So the loops stay the same.
- The address of an item is now its primary key, and not its position in the list.

Start the application, `python main.py`: the page shows the **six** items of the table.

Note:
items is now a local variable of the function index. The global list items is not used there any more; we will delete it when no function needs it.
Until the next slide the links do not work yet: item_detail still counts the positions of the list.
"no such table: item" in the terminal: run python create_database.py first.

---

## The page of one item: a value in SQL

> `/items/4` asks for the item with the key 4. The value from the address comes into the SQL in the place of `?`.

**`main.py`** - replace the function `item_detail`

```python
@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: str):
    rows = database.query("SELECT * FROM item WHERE item_id = ?", [item_id])
    if len(rows) == 0:
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = rows[0]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)
```

- Every `?` is a place for one value. The values are in a list, in the same order: `[item_id]`.
- The answer is always a list: with one row, or empty if there is no such item.
- **Never** put a value into the text of the SQL yourself, with `+` or an f-string: the user could type a piece of SQL.

Note:
item_id is a text, "4": SQLite compares it with the numbers of the column by itself. For /items/abc the answer is empty.
Typing SQL into a form is a well-known attack, SQL injection. A value that comes in the place of ? is always only a value, whatever it contains - also a name with a quote, like Miller's Crossing.

---

## Adding and clearing

> The two functions change the table instead of the list. The line `global items` is not needed any more.

**`main.py`** - replace the function `add_item`

```python
@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form("")):
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change("INSERT INTO item (name, price) VALUES (?, ?)", [name, number])
    return RedirectResponse("/", status_code=303)
```

**`main.py`** - replace the function `clear_items`

```python
@app.post("/items/clear")
def clear_items():
    database.change("DELETE FROM item")
    return RedirectResponse("/", status_code=303)
```

- The check is the same as before. Two values, so two `?`, and a list of two values.

Note:
DELETE FROM item has no WHERE: all the rows are removed.

---

## The list is not needed any more

**`main.py`** - replace `title` and the list `items`

```python
title = "Shopping list"
```

| Lecture 03: a list in memory | Now: a table in `shopping.db` |
|---|---|
| the global variable `items` | `SELECT * FROM item` |
| `items[position]` | `SELECT ... WHERE item_id = ?` |
| `items.append({...})` | `INSERT INTO item ...` |
| `items = []` | `DELETE FROM item` |

- Try it: add an item, stop the program with Ctrl+C, and start it again. **The item is still there.**

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    items = database.query("SELECT * FROM item ORDER BY item_id")
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: str):
    rows = database.query("SELECT * FROM item WHERE item_id = ?", [item_id])
    if len(rows) == 0:
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = rows[0]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form("")):
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change("INSERT INTO item (name, price) VALUES (?, ?)", [name, number])
    return RedirectResponse("/", status_code=303)


@app.post("/items/clear")
def clear_items():
    database.change("DELETE FROM item")
    return RedirectResponse("/", status_code=303)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        <a href="/items/{{ item.item_id }}">{{ item.name }}</a>: {{ item.price }} RSD
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>

<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>

<h2>A new item</h2>
<form method="post" action="/items/add">
    Name: <input name="name" size="12">
    Price: <input name="price" size="6"> RSD
    <button>Add</button>
</form>
<br>
<form method="post" action="/items/clear">
    <button>Clear the list</button>
</form>
{% endblock %}
```

</details>

Note:
The new item is also in the console: SELECT * FROM item; The console and the application use the same file.

---

<!-- .slide: class="exercise" -->
## Exercise 3: delete one item

<div class="columns steps"><div>

In `shopping-list-db`, the page of an item gets a button *Delete*:

1. `templates/item_detail.html`: above the link *Back to the list* add a `POST` form. Its action is `/items/{{ item.item_id }}/delete`, and it has only the button *Delete*.
2. `main.py`: add this function below `clear_items`, and write the SQL instead of `...`. The statement deletes the row with this `item_id`; write `?` in the place of the value.

```python
@app.post("/items/{item_id}/delete")
def delete_item(item_id: str):
    database.change("...", [item_id])
    return RedirectResponse("/", status_code=303)
```

Check it: open the page of the pen, and press *Delete*. The pen is gone from the list - also after a restart.

</div><div>

The result:

![The page localhost:8000/items/2: PEN, Price: 120 RSD, with VAT 144.0 RSD, the button Delete, and the link Back to the list](images/db-exercise-3.png)

</div></div>

<details><summary>Solution</summary>

**`templates/item_detail.html`** - add above the line `<p><a href="/">Back to the list</a></p>`

```html
<form method="post" action="/items/{{ item.item_id }}/delete">
    <button>Delete</button>
</form>
```

**`main.py`** - add below the function `clear_items`

```python
@app.post("/items/{item_id}/delete")
def delete_item(item_id: str):
    database.change("DELETE FROM item WHERE item_id = ?", [item_id])
    return RedirectResponse("/", status_code=303)
```

</details>

Note:
About 10 minutes.
A typical mistake: DELETE FROM item without WHERE deletes everything. python create_database.py brings the first data back.

---

## Step 02: a second table

> Every item should belong to a category: school, food or home. Where do we write it?

<div class="columns"><div>

The table `item`:

| item_id | name | price | category_id |
|---|---|---|---|
| 1 | notebook | 1250 | 1 |
| 2 | pen | 120 | 1 |
| 3 | backpack | 4500 | 1 |
| 4 | milk | 150 | 2 |
| 5 | bread | 90 | 2 |
| 6 | lamp | 2300 | 3 |

</div><div>

The table `category`:

| category_id | category_name |
|---|---|
| 1 | school |
| 2 | food |
| 3 | home |

</div></div>

- The name of a category is written only once. An item holds only its **number**: milk has the category 2, *food*.
- `category_id` in `item` is a **foreign key**: the primary key of a row of another table.

Note:
To rename food to groceries, one row is changed. If the name were written with every item, it would have to be changed in many rows - and misspelled in some of them.

---

<!-- .slide: class="listing" -->
## The two tables, in SQL

**`tables.sql`** - the whole file. Then make the database again: `python create_database.py`

```sql
DROP TABLE IF EXISTS item;
DROP TABLE IF EXISTS category;

CREATE TABLE category (
    category_id    INTEGER PRIMARY KEY,
    category_name  TEXT
);

CREATE TABLE item (
    item_id      INTEGER PRIMARY KEY,
    name         TEXT,
    price        INTEGER,
    category_id  INTEGER REFERENCES category (category_id)
);

INSERT INTO category (category_name) VALUES ('school');
INSERT INTO category (category_name) VALUES ('food');
INSERT INTO category (category_name) VALUES ('home');

INSERT INTO item (name, price, category_id) VALUES ('notebook', 1250, 1);
INSERT INTO item (name, price, category_id) VALUES ('pen', 120, 1);
INSERT INTO item (name, price, category_id) VALUES ('backpack', 4500, 1);
INSERT INTO item (name, price, category_id) VALUES ('milk', 150, 2);
INSERT INTO item (name, price, category_id) VALUES ('bread', 90, 2);
INSERT INTO item (name, price, category_id) VALUES ('lamp', 2300, 3);
```

Note:
REFERENCES category (category_id) says that the column is a foreign key: its values are keys of the table category.
The application still works with the new tables, as before: SELECT * FROM item only gives one column more.
The categories come first: the items use their numbers.

---

## INNER JOIN: two tables in one query

> The table `item` has only the number of the category. To get its name too, a query joins the two tables. In the console:

```sql
SELECT name, price, category_name
FROM item
INNER JOIN category ON category.category_id = item.category_id;
```

```text
('notebook', 1250, 'school')
('pen', 120, 'school')
('backpack', 4500, 'school')
('milk', 150, 'food')
('bread', 90, 'food')
('lamp', 2300, 'home')
```

- `INNER JOIN` puts next to every item the row of its category: the one with the same `category_id`.
- Both tables have a column `category_id`. So the name of the table stands before it, with a dot.
- `WHERE` and `ORDER BY` come after it, as in a query with one table.

Note:
The console: python -m sqlite3 shopping.db. The statement has three lines: the console waits for the semicolon.

---

## GROUP BY: one row for every category

> How much does every category cost? The rows are put into groups, and every group is summed on its own.

```sql
SELECT category_name, COUNT(*) AS number, SUM(price) AS total
FROM item
INNER JOIN category ON category.category_id = item.category_id
GROUP BY category_name;
```

```text
('food', 2, 240)
('home', 1, 2300)
('school', 3, 5870)
```

- `GROUP BY category_name` puts the rows with the same name of the category together.
- `COUNT(*)` and `SUM(price)` are then calculated for every group: one row for every category.
- `AS` gives a name to a column of the answer. In the template it is used like the others: `{{ row.total }}`.

Note:
The console does not show the names of the columns: AS is for the application. Exercise 4 uses this query.

---

## The page shows the categories

**`main.py`** - replace the line `items = database.query("SELECT * FROM item ORDER BY item_id")`

```python
    items = database.query("""
        SELECT item_id, name, price, category_name
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        ORDER BY item_id
    """)
    categories = database.query("SELECT * FROM category ORDER BY category_name")
```

**`main.py`** - replace the line `values = {"title": title, "items": items, ...}`

```python
    values = {"title": title, "items": items, "categories": categories, "total": total,
              "budget": budget, "message": message}
```

**`templates/index.html`** - replace the line `<a href="/items/{{ item.item_id }}">...`

```html
        <a href="/items/{{ item.item_id }}">{{ item.name }}</a>: {{ item.price }} RSD ({{ item.category_name }})
```

- The first query is the join of the last slides. A text in **triple quotes** can have several lines.
- The second one is for the form on the next slide: the list of all the categories.

Note:
Both changes of main.py are in the function index. The line with values is the last but one of the function.

---

## A new item gets a category

**`templates/index.html`** - add above the line `<button>Add</button>`

```html
    <select name="category_id">
        {% for category in categories %}
        <option value="{{ category.category_id }}">{{ category.category_name }}</option>
        {% endfor %}
    </select>
```

**`main.py`** - replace the function `add_item`

```python
@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form(""), category_id: str = Form("")):
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "INSERT INTO item (name, price, category_id) VALUES (?, ?, ?)",
        [name, number, category_id],
    )
    return RedirectResponse("/", status_code=303)
```

- A drop-down list: the user sees the **name** of the category, and the form sends its **key** - the `value`.

Note:
The drop-down list was explained in the lecture on HTML: select and option. Here the options are made by a loop.

---

## The result

<div class="columns"><div>

- Start the application. Add *tea*, 300 RSD, *food*: it is in the list, with its category.
- Restart the program: the tea is still there.
- In the console, `SELECT * FROM item;` shows the new row: `(7, 'tea', 300, 2)`.

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    items = database.query("""
        SELECT item_id, name, price, category_name
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        ORDER BY item_id
    """)
    categories = database.query("SELECT * FROM category ORDER BY category_name")
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "categories": categories, "total": total,
              "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: str):
    rows = database.query("SELECT * FROM item WHERE item_id = ?", [item_id])
    if len(rows) == 0:
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = rows[0]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form(""), category_id: str = Form("")):
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "INSERT INTO item (name, price, category_id) VALUES (?, ?, ?)",
        [name, number, category_id],
    )
    return RedirectResponse("/", status_code=303)


@app.post("/items/clear")
def clear_items():
    database.change("DELETE FROM item")
    return RedirectResponse("/", status_code=303)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        <a href="/items/{{ item.item_id }}">{{ item.name }}</a>: {{ item.price }} RSD ({{ item.category_name }})
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>

<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>

<h2>A new item</h2>
<form method="post" action="/items/add">
    Name: <input name="name" size="12">
    Price: <input name="price" size="6"> RSD
    <select name="category_id">
        {% for category in categories %}
        <option value="{{ category.category_id }}">{{ category.category_name }}</option>
        {% endfor %}
    </select>
    <button>Add</button>
</form>
<br>
<form method="post" action="/items/clear">
    <button>Clear the list</button>
</form>
{% endblock %}
```

</details>

</div><div>

![The shopping list in the browser: six items, each with its category in parentheses, the total 8410 RSD, the budget, and the form for a new item with a drop-down list of the categories](images/db-categories.png)

</div></div>

Note:
The whole main.py under the button is without the function of Exercise 3, delete_item.

---

<!-- .slide: class="exercise" -->
## Exercise 4: a page with the categories

<div class="columns steps"><div>

In `shopping-list-db`, a new page shows how many items every category has, and their total:

1. `main.py`: add this function below `clear_items`. Instead of `...` write the query of the slide *GROUP BY*.

```python
@app.get("/categories")
def categories(request: Request):
    rows = database.query("""
        ...
    """)
    values = {"categories": rows}
    return templates.TemplateResponse(request, "categories.html", values)
```

2. `templates/categories.html`, a new page that extends the layout: the title and the heading *Categories*, and a list `<ul>` with one `<li>` for every category. Its values are `category_name`, `number` and `total`.
3. `templates/menu.html`: the link *Categories*, to `/categories`.

</div><div>

The result:

![The page localhost:8000/categories: food: 2 items, 240 RSD; home: 1 items, 2300 RSD; school: 3 items, 5870 RSD](images/db-exercise-4.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - add below the function `clear_items`

```python
@app.get("/categories")
def categories(request: Request):
    rows = database.query("""
        SELECT category_name, COUNT(*) AS number, SUM(price) AS total
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        GROUP BY category_name
    """)
    values = {"categories": rows}
    return templates.TemplateResponse(request, "categories.html", values)
```

<div class="columns"><div>

**`templates/categories.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}Categories{% endblock %}

{% block content %}
<h1>Categories</h1>
<ul>
    {% for category in categories %}
    <li>{{ category.category_name }}: {{ category.number }} items, {{ category.total }} RSD</li>
    {% endfor %}
</ul>
{% endblock %}
```

</div><div>

**`templates/menu.html`** - the whole file

```html
<nav>
    <a href="/">Shopping list</a>
    <a href="/categories">Categories</a>
    <a href="/about">About</a>
</nav>
```

</div></div>

</details>

Note:
About 15 minutes.
A category without items is not on the page: INNER JOIN gives only the pairs that fit.

---

## Summary

- A **database** keeps the data that has to last. SQLite keeps it in one file.
- The data is in **tables**. A **primary key** is the number of a row, a **foreign key** is the number of a row of another table.
- `CREATE TABLE` makes a table. `INSERT`, `UPDATE` and `DELETE` change its rows.
- `SELECT ... FROM ... WHERE ... ORDER BY` reads them. `COUNT` and `SUM` calculate, `INNER JOIN` joins two tables, `GROUP BY` calculates for every group.
- In Python: `database.query(...)` and `database.change(...)`. The values come in the place of `?`.

Note:
Things to try: add an item in the console with INSERT, and reload the page. Delete it there, and reload the page again.

---

## Next: the actors, and the project

> Module 06 is a ready-made application: the actors of module 04, with their data in a database.

| Step of module 06 | What it uses | In this lecture |
|---|---|---|
| `01-actors-db` | the table `actor`; showing, adding, changing and deleting | step 01, exercise 3 |
| `02-actors-countries-db` | a second table, `country`; a drop-down list; a page with `GROUP BY` | step 02, exercise 4 |
| `03-actors-filter` | only the actors of one country: a `GET` form and `WHERE` | new |

- **The project** of the course is an application of this kind: [My budget](https://github.com/kartelj/ekof_dss/blob/main/project.md). Every part of it has an example in the lectures or in module 06.

Note:
Module 06 shows two things that this lecture does not: a form that changes a row, with UPDATE - the form is the one of module 04, step 04-actor-edit - and a page that shows only some of the rows.
The project is described in its own document, project.md, with pictures of all the pages and the points of every part.

---

<!-- .slide: class="exercise" -->
## Assignment: a film site with a database

<div class="columns"><div>

![The page localhost:8000: the list of three films, sorted by year: 1979 Alien, 1996 Fargo, 2001 Amélie, and the sentence Number of films: 3](images/db-film-index.png)

</div><div>

![The page localhost:8000/films/1: Fargo, Year: 1996, Director: Joel Coen, the button Delete, and the link Back to the list](images/db-film-detail.png)

</div><div>

![The page localhost:8000/new: a form with the fields Title, Year and Director, and the button Add](images/db-film-new.png)

</div></div>

| Address | The function | What it does |
|---|---|---|
| `GET /` | `index` | shows the films, sorted by year, and their number |
| `GET /films/{film_id}` | `film_detail` | shows one film, or the page of the error |
| `GET /new` | `new_film` | shows the form for a new film |
| `POST /films/add` | `add_film` | checks the values, adds the film, and goes back to `/` |
| `POST /films/{film_id}/delete` | `delete_film` | deletes the film, and goes back to `/` |

Note:
About 45 minutes. One table, film, and three pages. The next slides say how to make it, and how to check it.

---

<!-- .slide: class="exercise" -->
## Assignment, part 1: the database

1. Copy the folder `shopping-list-db`, and call the copy `film-site`.
2. In `create_database.py` and in `database.py` change the name of the file: `films.db` instead of `shopping.db`.
3. `tables.sql`: delete the old text, and write the table `film` with the columns `film_id`, `title`, `year` and `director` - as the table `item` in step 01. Then these rows:

```sql
INSERT INTO film (title, year, director) VALUES ('Fargo', 1996, 'Joel Coen');
INSERT INTO film (title, year, director) VALUES ('Amélie', 2001, 'Jean-Pierre Jeunet');
INSERT INTO film (title, year, director) VALUES ('Alien', 1979, 'Ridley Scott');
```

4. Run `python create_database.py`, and check it in the console, `python -m sqlite3 films.db`:

```text
sqlite> SELECT * FROM film ORDER BY year;
(3, 'Alien', 1979, 'Ridley Scott')
(1, 'Fargo', 1996, 'Joel Coen')
(2, 'Amélie', 2001, 'Jean-Pierre Jeunet')
```

Note:
The file shopping.db of the copied folder is not needed any more: delete it.

---

<!-- .slide: class="exercise" -->
## Assignment, part 2: the program and the pages

Every function has its model in the shopping list. Write them one after the other, and try each of them:

| In `main.py` | Its model | The template |
|---|---|---|
| `index` | `index`, without the budget and the categories | `index.html`: the list, and the number of the films |
| `film_detail` | `item_detail` | `film_detail.html`: the year, the director, and the form with *Delete* |
| `new_film` | `about` | `new_film.html`: the form with the fields `title`, `year` and `director` |
| `add_film` | `add_item` | `error.html`: *Type a title, a director, and a year that is a whole number.* |
| `delete_film` | `delete_item` of Exercise 3 | |

- `layout.html`: the title is *Films*. `menu.html`: the links are *Films* (`/`) and *A new film* (`/new`).
- The rest of the shopping list is not needed: delete its functions, and the pages `item_detail.html` and `about.html`.

Note:
The year is checked with to_number, like the price. The title and the director must not be empty.
Start with index: leave out the other functions until the page / works.

---

<!-- .slide: class="exercise" -->
## Assignment: how to check it

- The page `/` shows *Alien* (1979), *Fargo* (1996) and *Amélie* (2001), in this order, and *Number of films: 3*.
- Every title leads to the page of its film. `/films/99` and `/films/abc` show *There is no such film.*
- Add *Heat*, 1995, Michael Mann: it is the second film of the list. Press F5: it is not added again.
- Stop the program, and start it again: *Heat* is still there.
- Add a film without a title, or with the year `abc`: the page of the error says what is wrong.
- Open the page of *Heat*, and press *Delete*: there are three films again.

A solution: [exercises/05-01-databases-sql/film-site](https://github.com/kartelj/ekof_dss/tree/main/exercises/05-01-databases-sql/film-site)

Note:
The solutions of the exercises 3 and 4 are in the same folder, exercises/05-01-databases-sql: exercise-3 and exercise-4.

---

# Thanks for your attention!
