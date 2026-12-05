"""
The database of the shopping list: the SQLite file shopping.db in this folder.

The first time the application starts, the file does not exist yet: create_database()
makes it from the two SQL scripts of the folder database. To start again with the
first data, stop the application and delete the file shopping.db.

The application uses two functions: query() for a SELECT, and change() for an INSERT,
an UPDATE or a DELETE. Each of them opens a connection, sends one statement, and
closes the connection again.
"""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATABASE_FILE = BASE_DIR / "shopping.db"


def connect() -> sqlite3.Connection:
    """Opens a connection to the database. Whoever opens it, closes it with close()."""
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row  # the values of a row can be reached by the names of the columns
    # SQLite checks foreign keys only if this is switched on - for every connection
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_database() -> None:
    """Makes the file shopping.db with its tables and the first rows - if it does not exist yet."""
    if DATABASE_FILE.exists():
        return
    connection = connect()
    for script in ["create-tables.sql", "insert-data.sql"]:
        connection.executescript((BASE_DIR / "database" / script).read_text(encoding="utf-8"))
    connection.close()


def query(sql: str, parameters: tuple = ()) -> list[dict]:
    """Sends a SELECT, and returns its rows as a list of dictionaries."""
    connection = connect()
    rows = connection.execute(sql, parameters).fetchall()
    connection.close()
    result = []
    for row in rows:
        result.append(dict(row))  # the names of the columns are the keys
    return result


def change(sql: str, parameters: tuple = ()) -> None:
    """Sends a statement that changes the data - INSERT, UPDATE or DELETE - and saves the change."""
    connection = connect()
    connection.execute(sql, parameters)
    connection.commit()  # without commit the change would be lost
    connection.close()
