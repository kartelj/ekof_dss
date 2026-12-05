# 05 - Databases with SQLite

The sample of the lecture [Introduction to databases and SQL](../../presentations/05-01-databases-sql.md):
the shopping list of module 03 (step 09), with its items in a SQLite database. SQLite needs no installation and no
server: a database is a single file, and the module `sqlite3` that works with it is a part of Python.

## The shopping list, with a database

```text
cd shopping-list-db
python main.py
```

Then open <http://localhost:8000>. The first start makes the database `shopping.db` in the folder of the application,
from the scripts `database/create-tables.sql` and `database/insert-data.sql`. Add an item, stop the application and
start it again: the item is still there. To start again with the first data, stop the application and delete
`shopping.db`.

```mermaid
erDiagram
    category ||--o{ item : "category_id"
    category {
        integer category_id PK
        text name
    }
    item {
        integer item_id PK
        text name
        integer price
        integer category_id FK
    }
```

| File | Purpose |
|---|---|
| `main.py` | the pages: the same as in step 09 of module 03, but every function sends SQL instead of changing a list |
| `database.py` | the connection to `shopping.db`: `create_database()`, `query()` for a `SELECT`, `change()` for the rest |
| `database/create-tables.sql` | the tables `category` and `item` |
| `database/insert-data.sql` | the first rows |
| `database/queries.sql` | the queries of the lecture |
| `templates/`, `static/` | the pages, as in module 03; every item also shows its category |

## SQL by hand: the console

The queries of the lecture are typed in the console of SQLite that Python has built in. In the folder
`shopping-list-db`, after the first start of the application:

```text
python -m sqlite3 shopping.db
sqlite> SELECT name, price FROM item WHERE price >= 1000;
('notebook', 1250)
('backpack', 4500)
('lamp', 2300)
sqlite> .quit
```

In module 06 the actors application of module 04 keeps its data in a database in the same way.
