import sqlite3
from pathlib import Path

FOLDER = Path(__file__).parent  # the folder of this file

sql = (FOLDER / "tables.sql").read_text(encoding="utf-8")
connection = sqlite3.connect(FOLDER / "shopping.db")
connection.executescript(sql)
connection.close()
print("The database is ready.")
