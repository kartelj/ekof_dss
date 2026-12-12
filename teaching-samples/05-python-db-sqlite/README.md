# 05 - Databases with SQLite

The samples of the lecture [Introduction to databases and SQL](../../presentations/05-01-databases-sql.md):
the shopping list of module 03 (step 08), with its items in a SQLite database. SQLite needs no installation and no
server: a database is a single file, and the module `sqlite3` that works with it is a part of Python.

## The shopping list, with a database

Every folder is a complete application. Make its database once, and then start it:

```text
cd 01-items-db
python create_database.py
python main.py
```

Then open <http://localhost:8000>. Add an item, stop the application and start it again: the item is still there.

`create_database.py` makes the file `shopping.db` from `tables.sql`. Run it again whenever you want the first data back.

| Step | What is new |
|---|---|
| `01-items-db` | the items are in the table `item`: `SELECT`, `INSERT` and `DELETE` in `main.py` |
| `02-categories-db` | a second table, `category`: every item belongs to a category, and the list shows its name (`INNER JOIN`) |

The lecture builds both of them, slide by slide, from the last step of the shopping list. The folders are here to
compare your files with them, or to start from the middle.

| File | Purpose |
|---|---|
| `tables.sql` | the tables and their first rows |
| `create_database.py` | makes `shopping.db` from `tables.sql` |
| `database.py` | two functions: `query` for a `SELECT`, `change` for `INSERT`, `UPDATE` and `DELETE` |
| `main.py` | the pages: the same as in module 03, but every function sends SQL instead of using a list |
| `templates/`, `static/` | the pages and the style sheet, as in module 03 |

The tables of `02-categories-db`:

```mermaid
erDiagram
    category ||--o{ item : "category_id"
    category {
        integer category_id PK
        text category_name
    }
    item {
        integer item_id PK
        text name
        integer price
        integer category_id FK
    }
```

## SQL by hand: the console

The queries of the lecture are typed in the console of SQLite that Python has built in. In the folder of the
application, after `python create_database.py`:

```text
python -m sqlite3 shopping.db
sqlite> SELECT name, price FROM item WHERE price >= 1000;
('notebook', 1250)
('backpack', 4500)
('lamp', 2300)
sqlite> .quit
```

In module 06 the actors application of module 04 keeps its data in a database in the same way.
