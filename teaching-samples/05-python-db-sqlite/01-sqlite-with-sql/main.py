"""
Using a database from Python by writing the SQL statements ourselves.

    python main.py

The module sqlite3 is a part of Python - nothing has to be installed.
Every run adds one row, so run the program several times and watch the table grow.
"""

from pathlib import Path

import sqlite_service

DATABASE_FILE = Path(__file__).parent / "actors.db"


def main():
    connection = sqlite_service.connect(DATABASE_FILE)
    sqlite_service.create_table(connection)

    # Fetch data
    result = sqlite_service.get_data(connection)
    print("Data from table:")
    for row in result:
        print(dict(row))

    # Insert data
    new_id = sqlite_service.insert_data(connection, "Franco", "Nero")
    print("Insert response:")
    print("actor_id of the new row:", new_id)

    connection.close()


if __name__ == "__main__":
    main()
