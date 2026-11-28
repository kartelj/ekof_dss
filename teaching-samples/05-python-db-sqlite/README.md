# 05 - Databases with SQLite

SQLite is a relational DBMS that needs no installation and no server: a database is a single file,
and the library that works with it is a part of Python.

## The databases of the course

```text
cd database
python create_databases.py
```

creates the two databases from the SQL scripts:

| Database | Design | Scripts |
|---|---|---|
| `VanityFair01/VanityFair01.db` | everything about a film in one table, `movie` | `create-tables.sql`, `insert-table-data.sql` |
| `VanityFair02/VanityFair02.db` | genres and states in tables of their own, referenced by foreign keys; a view | `create-tables.sql`, `create-views.sql`, `insert-table-data.sql` |

```mermaid
erDiagram
    genre ||--o{ movie : "genre_id"
    state ||--o{ movie : "state_id"
    genre {
        integer genre_id PK
        text name
        text short_name
    }
    state {
        integer state_id PK
        text name
        text code
    }
    movie {
        integer movie_id PK
        text title
        integer genre_id FK
        integer state_id FK
        integer lasting
        real imdb_score
        integer year
        numeric profit
    }
```

The files `queries.sql` contain the queries of the lecture *Introduction to SQL*. Execute them one by one in a tool
for SQLite - for example the command-line shell `sqlite3`:

```text
sqlite3 VanityFair02/VanityFair02.db
sqlite> .headers on
sqlite> .mode column
sqlite> SELECT title, year FROM movie WHERE year < 1995;
sqlite> .quit
```

Some of the queries change the data. To get the original databases back, run `create_databases.py` again.

## Using a database from Python

The sample `01-sqlite-with-sql` sends SQL statements itself, with the module `sqlite3` of Python:

```text
cd 01-sqlite-with-sql
python main.py
```

The program creates its database (`actors.db`) on the first run, shows the rows of the table `actor`,
and adds one row. Run it several times. The functions that talk to the database are in `sqlite_service.py`.

In module 06 the actors application of module 04 keeps its data in a database in the same way.
