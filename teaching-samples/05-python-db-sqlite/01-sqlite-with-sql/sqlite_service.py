"""
Reads and writes the table actor by sending SQL statements to a SQLite database.

The functions receive the connection as their first parameter: main.py opens it once,
hands it to every function, and closes it at the end.
"""

import sqlite3
from pathlib import Path


def connect(database_file: Path) -> sqlite3.Connection:
    """Opens the database; the file is created if it does not exist yet."""
    connection = sqlite3.connect(database_file)
    # with this setting the columns of a row can be reached by their names
    connection.row_factory = sqlite3.Row
    return connection


def create_table(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS actor (
            actor_id       INTEGER PRIMARY KEY,
            last_name      TEXT NOT NULL,
            first_name     TEXT NOT NULL,
            country_code   TEXT NULL,
            date_of_birth  TEXT NULL,
            created_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


def get_data(connection: sqlite3.Connection) -> list[sqlite3.Row]:
    cursor = connection.execute("SELECT * FROM actor")
    return cursor.fetchall()


def insert_data(connection: sqlite3.Connection, first_name: str, last_name: str) -> int:
    # The values are NOT glued into the text of the statement. Each question mark
    # is replaced by the DBMS with one value from the tuple - safely, whatever the
    # value contains.
    cursor = connection.execute(
        "INSERT INTO actor (first_name, last_name) VALUES (?, ?)",
        (first_name, last_name),
    )
    connection.commit()  # without commit the change would be lost
    return cursor.lastrowid
