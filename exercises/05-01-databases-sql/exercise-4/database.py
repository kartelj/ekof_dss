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
