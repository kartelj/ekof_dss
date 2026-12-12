# 06 - The complete system: a web application with a database

The actors application of module 04, with its data in a SQLite database:

```text
browser  <-- HTML -->  web application  <-- SQL -->  database
                       localhost:8000                actors.db
```

Every folder is a complete application. Make its database once, and then start it:

```text
cd 01-actors-db
python create_database.py
python main.py
```

Then open <http://localhost:8000>. `create_database.py` makes the file `actors.db` from `tables.sql`. Run it again
whenever you want the first data back.

| Step | What the application can do now | What is new | In the lecture [Introduction to databases and SQL](../../presentations/05-01-databases-sql.md) |
|---|---|---|---|
| `01-actors-db` | the same as the last step of module 04, but nothing is lost when it is restarted | the table `actor`; `SELECT`, `INSERT`, `UPDATE` and `DELETE` in `main.py` | step 01, exercise 3 |
| `02-actors-countries-db` | choose the country of an actor from a list, add a country, show how many actors every country has | a second table, `country`; `INNER JOIN` and `GROUP BY` | step 02, exercise 4 |
| `03-actors-filter` | show only the actors of one country | a `GET` form and `WHERE`: `/?country_id=2` | new |

## The files

```text
tables.sql                     the tables and their first rows
create_database.py             makes actors.db from tables.sql
database.py                    two functions: query for SELECT, change for INSERT, UPDATE and DELETE
main.py                        one function for every address, each with its SQL
templates/                     the pages, as in module 04
```

The tables of the steps 02 and 03:

```mermaid
erDiagram
    country ||--o{ actor : "country_id"
    country {
        integer country_id PK
        text country_name
    }
    actor {
        integer actor_id PK
        text name
        integer born
        integer country_id FK
    }
```

## What to look at

- **A list, or a table.** The pages of `01-actors-db` are the pages of module 04. Only the functions in `main.py` are
  different:

  | | Module 04, `05-actor-delete` | Module 06, `01-actors-db` |
  |---|---|---|
  | all the actors | `actors` | `SELECT * FROM actor ORDER BY name` |
  | one actor | `actors[position]` | `SELECT * FROM actor WHERE actor_id = ?` |
  | a new actor | `actors.append({...})` | `INSERT INTO actor (name, country, born) VALUES (?, ?, ?)` |
  | a change | `actors[position] = {...}` | `UPDATE actor SET name = ?, country = ?, born = ? WHERE actor_id = ?` |
  | deleting | `actors.pop(position)` | `DELETE FROM actor WHERE actor_id = ?` |

- **The country from a list** (`02-actors-countries-db`). The form does not send the name of the country, but its number:
  `<option value="2">USA</option>` sends `country_id=2`. On the page of an actor the list already shows its country: in
  `actor_detail.html`, an `if` writes `selected` into the option of that country.
- **Why a second table.** In step 01 the country is a typed text: *USA* and *usa* would be two different countries. In
  step 02 the name of a country is written only once, and the actors hold its number.
- **The filter** (`03-actors-filter`). The function `index` gets the number of the country from the address. Without it,
  the query takes all the actors; with it, the query has one line more, `WHERE actor.country_id = ?`.
- **The data in the console.** `python -m sqlite3 actors.db` opens the database, as in the lecture.

The [project of the course](../../project.md) is an application of this kind.
