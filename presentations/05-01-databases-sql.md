# Introduction to databases and SQL

Developing Software Solutions

---

## Where does the data live?

> In lecture 03 the shopping list lived in a variable. The program restarted, and every new item was gone.

- A program keeps its variables in memory only while it runs. Data that has to last is written into a **database**.
- A **DBMS** (database management system) keeps the database, and answers the requests of programs: *read these rows*, *add this row* ...
- The requests are written in **SQL**, the language of databases.
- We use **SQLite**: a whole database is one file, and Python has SQLite built in. Nothing to install.

Note:
Other well-known DBMSs - PostgreSQL, MySQL, SQL Server, Oracle - run as a server, to which many programs connect over the network. The SQL of this lecture works in all of them, with small differences.
This lecture shows only what a web application with a database needs: the project of the course.

---

## The shopping list, with a database

> The shopping list of lecture 03 once more. Its items are now kept in a file: `shopping.db`.

<div class="columns"><div>

- `python main.py`, in the folder `shopping-list-db`.
- The first start makes the file `shopping.db`.
- Every item now has a **category**.
- Add an item, and restart the program: the item is still there.

</div><div>

![The shopping list in the browser: eight items, each with its category in parentheses, the total 9860 RSD, and the budget form](images/db-shopping-list.png)

</div></div>

Sample: `05-python-db-sqlite/shopping-list-db`

Note:
The samples are the archive 05-python-db-sqlite.zip of the course page. The command cd is given in the folder 05-python-db-sqlite.
The pages are those of step 09 of lecture 03: the list, the budget, a page for every item, adding, clearing.
To restart: stop the program with Ctrl+C, and start it again with python main.py.

---

## A database holds tables

> What is in the file? Two **tables**. A table is like a list of dictionaries in which every dictionary has the same keys.

<div class="columns"><div>

The table `item`:

| item_id | name | price | category_id |
|---|---|---|---|
| 1 | notebook | 1250 | 1 |
| 2 | pen | 120 | 1 |
| 3 | backpack | 4500 | 1 |
| 4 | milk | 150 | 2 |
| 5 | bread | 90 | 2 |
| 6 | coffee | 650 | 2 |
| 7 | lamp | 2300 | 3 |
| 8 | towel | 800 | 3 |

</div><div>

The table `category`:

| category_id | name |
|---|---|
| 1 | school |
| 2 | food |
| 3 | home |

- A **row** is one item. A **column** is one kind of value, like a key of the dictionary.
- Every column has a **type**: here whole numbers and texts.

</div></div>

---

## Keys: how the rows refer to each other

> How does an item say to which category it belongs? It holds the number of the category.

- A **primary key** identifies a row: `item_id` in `item`, `category_id` in `category`. No two rows have the same one. The DBMS gives it to every new row: 1, 2, 3 ...
- A **foreign key** holds the primary key of a row of another table: `category_id` in `item`. *Milk* has the category 2: *food*.
- So the name of a category is written only **once**. To rename *home* to *house*, one row is changed.
- The DBMS makes sure that the foreign keys are right: an item of the category 7, which does not exist, is refused.

Note:
The page of an item uses the primary key in its address: /items/4 is milk. In lecture 03 the number was the position in the list, and it changed when an item was removed; a primary key never changes.

---

## CREATE TABLE: making the tables

> The tables are made once, by a script: a text file with SQL statements.

```sql
CREATE TABLE category (
    category_id  INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL
);

CREATE TABLE item (
    item_id      INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL,
    price        INTEGER NOT NULL,
    category_id  INTEGER NOT NULL REFERENCES category (category_id)
);
```

- Every column has a name and a type: `INTEGER`, `REAL` (a decimal number), `TEXT`.
- `PRIMARY KEY`; `NOT NULL`: a value is required; `REFERENCES`: a foreign key.
- A statement ends with `;`. Capital letters for the words of SQL are a custom.

Sample: `05-python-db-sqlite/shopping-list-db/database/create-tables.sql`

Note:
There is no type for dates: a date is a TEXT in the form '2026-12-05' (year, month, day), and such texts sort in the order of time.
A missing value is called NULL. NOT NULL forbids it; without NOT NULL a column may stay empty.
Module 06 writes the foreign key on a line of its own, with a name: CONSTRAINT fk_actor_country FOREIGN KEY (country_id) REFERENCES country (country_id). It means the same.
SQLite does not check the types strictly: it would store a text in an INTEGER column. Other DBMSs refuse it.

---

## INSERT INTO: the first rows

> The first rows come from a second script. A row is added with `INSERT`.

```sql
INSERT INTO category (category_id, name)
VALUES (1, 'school'),
       (2, 'food'),
       (3, 'home');

INSERT INTO item (name, price, category_id)
VALUES ('notebook', 1250, 1),
       ('pen', 120, 1),
       ...
       ('towel', 800, 3);
```

- After the name of the table: the columns. After `VALUES`: one pair of parentheses for every row.
- A text is written in **single quotes**, a number without them.
- The items get no `item_id`: the DBMS gives them 1, 2, 3 ...

Sample: `05-python-db-sqlite/shopping-list-db/database/insert-data.sql`

Note:
The categories come first: an item may refer only to a category that already exists.
A quote inside a text is written twice: 'Miller''s Crossing'.

---

## The console: SQL by hand

> To try SQL, we open the database in the console of SQLite, which Python has built in.

```text
python -m sqlite3 shopping.db           # in the folder shopping-list-db
```

```text
sqlite> SELECT * FROM category;
(1, 'school')
(2, 'food')
(3, 'home')
sqlite> .quit
```

- After `sqlite>` we type an SQL statement, ended with `;`. A statement may take several lines.
- Every row of the result is printed in parentheses, its values separated by commas.
- `.quit` ends the console. A mistyped file name gives a new, empty database.

Note:
The console is started in the folder shopping-list-db, after the first start of the application, which has made shopping.db.
If the application then says "no such table: item", the console has made an empty shopping.db before the application made the real one: delete the file, and start the application again.
At its start the console prints its version and a short help. On macOS the command is python3 -m sqlite3.
Without the semicolon the console waits for the rest of the statement (the prompt ...). Type ; and press Enter.
A graphical tool, for example DB Browser for SQLite, shows the tables as tables; it is installed separately.

---

## SELECT: reading a table

> The most frequent statement asks for rows. It changes nothing.

<div class="columns"><div>

```sql
SELECT name, price FROM item;
```

- `SELECT` names the columns, `FROM` the table.
- `*` means all the columns.
- The result is again a table: 8 rows, 2 columns.

</div><div>

```text
('notebook', 1250)
('pen', 120)
('backpack', 4500)
('milk', 150)
('bread', 90)
('coffee', 650)
('lamp', 2300)
('towel', 800)
```

</div></div>

Note:
The rows come in no particular order - usually in the order in which they were added. ORDER BY, two slides further, sets the order.

---

## WHERE: choosing the rows

> Usually only some rows are wanted: those for which a condition holds.

```sql
SELECT name, price FROM item WHERE price >= 1000;
SELECT name, price FROM item WHERE category_id = 2 AND price < 500;
```

```text
('notebook', 1250)                ('milk', 150)
('backpack', 4500)                ('bread', 90)
('lamp', 2300)
```

- Comparisons: `=`, `<>` (not equal), `<`, `>`, `<=`, `>=`. Python has `==` and `!=`.
- Conditions are joined with `AND` and `OR`, and turned round with `NOT`.
- A text is compared in quotes, exactly: `WHERE name = 'milk'`.

Note:
The two results are printed side by side on the slide; the console prints them one after the other.

---

## LIKE and ORDER BY

> A search field looks for a part of a name. A list is shown in a chosen order.

```sql
SELECT name FROM item WHERE name LIKE 'b%';
SELECT name, price FROM item ORDER BY price DESC LIMIT 3;
```

```text
('backpack',)                     ('backpack', 4500)
('bread',)                        ('lamp', 2300)
                                  ('notebook', 1250)
```

- In a pattern, `%` is any text: `'b%'` begins with *b*, `'%e%'` contains an *e*.
- `ORDER BY` sorts from the smallest value, `DESC` from the largest.
- `LIMIT 3` keeps only the first three rows of the result.

Note:
A row with one value is printed with a comma: ('bread',) - a tuple with one element, as in the introduction to Python.
LIKE does not distinguish capital letters (for English letters): 'B%' finds the same rows.
Texts are sorted in the alphabetical order.

---

<!-- .slide: class="exercise" -->
## Exercise 1: the first queries

In the console, with `shopping.db`:

1. The names of the categories, in the alphabetical order.
2. The names and prices of the items cheaper than 200 RSD.
3. The items whose names contain an *o*, with their prices, from the cheapest.
4. Everything about the item number 4.

Expected: *food*, *home*, *school*; *pen*, *milk*, *bread*; *coffee*, *towel*, *notebook*; `(4, 'milk', 150, 2)`. *About 10 minutes.*

<details><summary>Solution</summary>

```sql
SELECT name FROM category ORDER BY name;
SELECT name, price FROM item WHERE price < 200;
SELECT name, price FROM item WHERE name LIKE '%o%' ORDER BY price;
SELECT * FROM item WHERE item_id = 4;
```

- 3: *coffee* 650, *towel* 800, *notebook* 1250. *Backpack* has no *o*.

</details>

---

## Counting and summing

> In lecture 03 the total was a loop in Python. SQL can calculate it as well.

```sql
SELECT COUNT(*), SUM(price), AVG(price), MIN(price), MAX(price) FROM item;
SELECT SUM(price) FROM item WHERE category_id = 1;
```

```text
(8, 9860, 1232.5, 90, 4500)
(5870,)
```

- These **aggregate functions** make one value from many rows: the number of rows, the sum, the average, the smallest, the largest.
- With `WHERE` they count only the chosen rows: the school items cost 5870 RSD.
- `AS` names a column of the result: `SELECT COUNT(*) AS count FROM item`. In Python, the name is the key of the row.

Note:
The console does not show the names of the columns; Python uses them (the slides on database.py).

---

## INNER JOIN: two tables in one query

> The table `item` holds only the number of the category. To show its name, a query joins the two tables.

```sql
SELECT item.name, category.name
FROM item
INNER JOIN category ON category.category_id = item.category_id;
```

```text
('notebook', 'school')   ('pen', 'school')   ('backpack', 'school')   ('milk', 'food')
('bread', 'food')        ('coffee', 'food')  ('lamp', 'home')         ('towel', 'home')
```

- `INNER JOIN ... ON ...` puts next to every item the row of `category` for which the condition holds: the same `category_id`.
- Both tables have a column `name`: the name of its table comes before it, `item.name`.
- `WHERE` and `ORDER BY` follow, as in a query of one table.

Note:
The console prints the eight rows one under the other; on the slide they are in two lines.
A join is how the page / of the shopping list shows the category of every item.

---

## GROUP BY: one row for every category

> How much does the school cost, and how much the food? The rows are put into groups, and every group is counted.

```sql
SELECT category.name, COUNT(*), SUM(item.price)
FROM item
INNER JOIN category ON category.category_id = item.category_id
GROUP BY category.name;
```

```text
('food', 3, 890)
('home', 2, 3100)
('school', 3, 5870)
```

- `GROUP BY` puts the rows with the same value together. The aggregate functions are then calculated for every group.
- The result has one row for every group.

---

<!-- .slide: class="exercise" -->
## Exercise 2: calculating and joining

In the console:

1. How many items cost 1000 RSD or more?
2. The average price of the food (the category 2).
3. The name and the category of every item cheaper than 500 RSD.
4. The price of the most expensive item of every category.

Expected: `(3,)`; `(296.6666666666667,)`; *pen - school*, *milk - food*, *bread - food*; *food* 650, *home* 2300, *school* 4500. *About 10 minutes.*

<details><summary>Solution</summary>

```sql
SELECT COUNT(*) FROM item WHERE price >= 1000;
SELECT AVG(price) FROM item WHERE category_id = 2;

SELECT item.name, category.name
FROM item
INNER JOIN category ON category.category_id = item.category_id
WHERE item.price < 500;

SELECT category.name, MAX(item.price)
FROM item
INNER JOIN category ON category.category_id = item.category_id
GROUP BY category.name;
```

</details>

---

## UPDATE and DELETE: changing the data

> A row is added with `INSERT`. Two more statements change the rows that are there.

```sql
INSERT INTO item (name, price, category_id) VALUES ('tea', 300, 2);
UPDATE item SET price = 140 WHERE item_id = 2;
DELETE FROM item WHERE item_id = 9;
```

- `UPDATE` gives new values to the rows that `WHERE` chooses. `DELETE` removes them.
- The row is usually chosen by its primary key. The tea has got the key 9.
- **Without `WHERE`, every row**: `DELETE FROM item;` empties the table - the button *Clear the list* does exactly that.
- In the console a change is saved at once. There is no undo.

Note:
To get the first data back: stop the application, delete shopping.db, and start the application again.
SET can change several columns at once: UPDATE item SET name = 'green tea', price = 350 WHERE item_id = 9;

---

## The database guards its rules

> The rules of `CREATE TABLE` are checked at every change - whichever program sends it.

```sql
PRAGMA foreign_keys = ON;
INSERT INTO item (name, price, category_id) VALUES ('ball', 900, 7);
INSERT INTO item (name, category_id) VALUES ('ball', 2);
DELETE FROM category WHERE category_id = 3;
```

```text
IntegrityError (SQLITE_CONSTRAINT_FOREIGNKEY): FOREIGN KEY constraint failed
IntegrityError (SQLITE_CONSTRAINT_NOTNULL): NOT NULL constraint failed: item.price
IntegrityError (SQLITE_CONSTRAINT_FOREIGNKEY): FOREIGN KEY constraint failed
```

- There is no category 7; the ball has no price; *home* still has items. Each change is refused, and nothing is changed.
- SQLite checks the foreign keys only after `PRAGMA foreign_keys = ON;`, in every new connection. Without it, the first and the third statements pass.

Note:
A PRAGMA is a setting of SQLite itself. The setting lasts until the console is closed. Other DBMSs always check foreign keys.

---

<!-- .slide: class="exercise" -->
## Exercise 3: changes

In the console, with the foreign keys switched on:

1. Add the category *sport*, and a ball of 1800 RSD in it. Reload the page of the shopping list.
2. The ball is on sale: 1500 RSD.
3. Try to delete the category *sport*. Then delete the ball, and then the category.

Expected: the page shows the ball at once, in the category *sport*; the first deletion of the category is refused. *About 10 minutes.*

<details><summary>Solution</summary>

```sql
PRAGMA foreign_keys = ON;
INSERT INTO category (name) VALUES ('sport');
SELECT * FROM category;
INSERT INTO item (name, price, category_id) VALUES ('ball', 1800, 4);
SELECT * FROM item WHERE name = 'ball';
UPDATE item SET price = 1500 WHERE item_id = 9;
DELETE FROM category WHERE category_id = 4;
DELETE FROM item WHERE item_id = 9;
DELETE FROM category WHERE category_id = 4;
```

- The two `SELECT` statements show the keys that the DBMS has given: 4 for *sport*, and 9 for the ball (if no other item was added).
- The application reads the same file: it shows every change of the console.

</details>

---

## The application talks to the database

> The application sends the same SQL as the console - from Python, with the module `sqlite3`.

![The complete system: the browser shows the pages to a person and talks HTML over HTTP with the web application at localhost:8000 - its pages and the module database.py, one program started with python main.py. The web application sends SQL, with the module sqlite3, to the database: the SQLite file shopping.db.](images/complete-system.svg)

- The browser talks only to the application, and only the application talks to the database.
- In the application, one module works with the database: `database.py`.

---

## `database.py`: a connection

> The application has one module for the database: `database.py`. Its first function opens the file.

```python
def connect() -> sqlite3.Connection:
    """Opens a connection to the database. Whoever opens it, closes it with close()."""
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row  # the values of a row can be reached by the names of the columns
    # SQLite checks foreign keys only if this is switched on - for every connection
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
```

- `sqlite3.connect` opens the file and gives a **connection**: through it, the program sends SQL.
- `row_factory`: every row of a result knows the names of its columns.
- `PRAGMA foreign_keys = ON`: as in the console, for every connection.

Sample: `05-python-db-sqlite/shopping-list-db/database.py`

Note:
DATABASE_FILE is the path of shopping.db: BASE_DIR / "shopping.db", as the templates are BASE_DIR / "templates".
import sqlite3 is at the beginning of the module: sqlite3 is a part of Python.
Every function of database.py opens its own connection and closes it again. For a small application that is simple and safe.

---

## query(): reading

> Every SELECT of the application goes through one function. It returns the rows as a list of dictionaries - as the list of lecture 03.

```python
def query(sql: str, parameters: tuple = ()) -> list[dict]:
    """Sends a SELECT, and returns its rows as a list of dictionaries."""
    connection = connect()
    rows = connection.execute(sql, parameters).fetchall()
    connection.close()
    result = []
    for row in rows:
        result.append(dict(row))  # the names of the columns are the keys
    return result
```

- `execute` sends one statement. `fetchall()` gives all the rows of the result. `close()` closes the connection.
- `dict(row)` makes a dictionary of a row. The parameters: the next slides.

Sample: `05-python-db-sqlite/shopping-list-db/database.py`

---

## The page / asks for the items

> The function of the page sends a query with a join. The template gets a list of dictionaries, as before.

```python
@app.get("/")
def index(request: Request, budget: int = 5000):
    items = database.query(
        """
        SELECT item.item_id, item.name, item.price, category.name AS category
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        ORDER BY item.item_id
        """
    )
```

- `AS category` names the column, so that every dictionary has the key `category`: the template writes `{{ item.category }}`.
- The rest of the function is that of lecture 03: the total, and the template.

Sample: `05-python-db-sqlite/shopping-list-db/main.py`

Note:
A text in triple quotes may take several lines: the SQL is written as in the console.
The function also asks for the categories, for the drop-down list of the form: database.query("SELECT category_id, name FROM category ORDER BY name").
total_price(items) is the loop of lecture 03, unchanged: every item is again a dictionary with the key "price".

---

## Values from the user: parameters

> The page of an item needs the number from the address. A value goes into SQL only as a **parameter**.

```python
@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: int):
    rows = database.query(
        """
        SELECT item.name, item.price, category.name AS category
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        WHERE item.item_id = ?
        """,
        (item_id,),
    )
    if len(rows) == 0:
        raise HTTPException(status_code=404, detail="Item not found")
```

- Every `?` is a place for one value. The values come in a tuple, in order. One value: `(item_id,)`.
- **Never** paste a value into the text of SQL, e.g. with an f-string. A typed `x' OR 'a' = 'a` would change the statement: this attack is called **SQL injection**.

Note:
After the check: item = rows[0], the price with VAT, and the template - as in lecture 03.
Without the comma, (item_id) is only a number in parentheses, not a tuple.
With a pasted value, a name like Miller's Crossing already breaks the statement: its quote ends the text. A parameter is always only a value, whatever it contains.

---

## change(): INSERT, UPDATE, DELETE

> A change is sent in the same way, and then saved with `commit()`.

<div class="columns"><div>

```python
def change(sql: str, parameters: tuple = ()) -> None:
    connection = connect()
    connection.execute(sql, parameters)
    connection.commit()
    connection.close()
```

</div><div>

```python
@app.post("/items/clear")
def clear_items():
    database.change("DELETE FROM item")
    return RedirectResponse(
        "/", status_code=status.HTTP_303_SEE_OTHER
    )
```

</div></div>

In the function `add_item`, the values of the form are the parameters of an `INSERT`:

```python
database.change(
    "INSERT INTO item (name, price, category_id) VALUES (?, ?, ?)",
    (name, price, category_id),
)
```

- `commit()` saves the change in the file. Without it, the change is lost when the connection closes.

Note:
The form has a third field: a drop-down list (select) of the categories, with the name category_id. Its options are made by a loop over the categories.
The return of clear_items is broken into three lines on the slide.
If the DBMS refuses a change, execute raises an IntegrityError, and the page answers 500 Internal Server Error. Module 06 catches the error and shows the reason as a message.

---

## The first start: create_database()

> The file `shopping.db` is made by the application itself, from the two scripts.

```python
def create_database() -> None:
    if DATABASE_FILE.exists():
        return
    connection = connect()
    for script in ["create-tables.sql", "insert-data.sql"]:
        connection.executescript((BASE_DIR / "database" / script).read_text(encoding="utf-8"))
    connection.close()
```

- `main.py` calls it once, at the start: `database.create_database()`.
- `executescript` executes all the statements of a script.
- When the file exists, nothing is done. **A change of the scripts takes effect only after `shopping.db` is deleted.**

Note:
The scripts are in the folder database, next to database.py.
The .db files are not kept in git: the scripts are the source, and the database is made from them.
On Windows a file that is open in the console cannot be deleted: quit the console first.

---

## From a list in memory to a database

> What has changed since step 09 of lecture 03? Only the places that used the list.

| Step 09: a list in memory | Now: a table in `shopping.db` |
|---|---|
| the global variable `items` | the table `item` |
| `items.append({...})` | `INSERT INTO item ...` |
| `global items` and `items = []` | `DELETE FROM item` |
| `items[number]`: the position | `WHERE item.item_id = ?`: the primary key |
| lost at a restart | kept in the file |

- The templates hardly changed: the rows come as dictionaries.
- Every user of the application sees the same data, as before.

---

<!-- .slide: class="exercise" -->
## Exercise 4: delete one item

In a copy of `shopping-list-db`:

1. The page of an item gets a POST form with the button *Delete*. It is sent to `/items/{item_id}/delete`.
2. The function of this route deletes the row with that key, and sends the browser to `/`.
3. The template `item_detail.html` needs the key: add `item.item_id` to the `SELECT` of the page.

Expected: after *Delete* the item is gone from the list - also after a restart. *About 15 minutes.*

<details><summary>Solution</summary>

```python
@app.post("/items/{item_id}/delete")
def delete_item(item_id: int):
    database.change("DELETE FROM item WHERE item_id = ?", (item_id,))
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
```

```sql
        SELECT item.item_id, item.name, item.price, category.name AS category
```

```html
<form method="post" action="/items/{{ item.item_id }}/delete">
    <button>Delete</button>
</form>
```

</details>

---

## Summary

- A **database** keeps data that has to last. A **DBMS** - here SQLite, one file - guards it.
- Data is kept in **tables**. A **primary key** identifies a row, a **foreign key** refers to a row of another table.
- `CREATE TABLE` makes a table, `INSERT` adds rows, `UPDATE` and `DELETE` change them.
- `SELECT ... FROM ... WHERE ... ORDER BY`; `COUNT`, `SUM`; `INNER JOIN`; `GROUP BY`.
- From Python: `connect`, `execute`, `fetchall`, `commit`. Values only as **parameters** (`?`).

Note:
Things to try: start the application, add an item, and find it in the console with SELECT. Delete it in the console, and reload the page.

---

## Next: the complete system, and the project

> Module 06 is the actors application of module 04, with its data in a database. The project of the course is a system of this kind.

- `06-python-fastapi-sqlite`: the tables `actor` and `country`, a foreign key, and a `database.py` with `query()` and `change()`.
- A refused change - a country that still has actors is deleted - becomes a message on the page.
- **The project**, in the same way: your tables in `create-tables.sql`, the first rows in `insert-data.sql`, `database.py`, and a function with SQL for every page and every button.

Note:
In module 06 the SQL is in services: modules with the functions that the pages call (actor_service.py, country_service.py). Its query() returns the rows of sqlite3 without making dictionaries of them; a value is read in the same way, row["first_name"].

---

<!-- .slide: class="exercise" -->
## Assignment: the film site, with a database

The film site of the assignment of lecture 03 keeps its films in a database:

1. `database/create-tables.sql`: the table `film` - `film_id`, `title`, `year`, `director`. `database/insert-data.sql`: three films.
2. `database.py`: as in the shopping list, with the file `films.db`.
3. `/`: the number of films, with `COUNT(*)`.
4. `/films`: the films, sorted by year. Every title is a link to the page of its film: `/films/1`, `/films/2` ...
5. `/films/{film_id}`: one film, or 404. `/films/add`: an `INSERT`, then Post/Redirect/Get.

*About 40 minutes.*

---

<!-- .slide: class="exercise" -->
## Assignment: how to check it

- The home page says that there are 3 films; the list is sorted by year.
- Add *Heat*, 1995, Michael Mann: it is the first film of the list, the oldest one.
- Stop the program and start it again: *Heat* is still there.
- `/films/99` answers `{"detail":"Film not found"}` with the status 404.
- In the console: `SELECT * FROM film;` shows the same films as the page.

A solution, with a short description: [exercises/05-01-databases-sql](https://github.com/kartelj/ekof_dss/tree/main/exercises/05-01-databases-sql)

---

# Thanks for your attention!
