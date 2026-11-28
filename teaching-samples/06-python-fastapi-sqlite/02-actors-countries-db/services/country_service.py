"""
The country service: the functions that a page calls when it needs countries.

The countries are kept in the table country of the database actors.db (see database.py).
The functions that change the data return True if the change has been made, and False
if the database has refused it - the reason is added to the messages. The database
refuses, for example, to delete a country that still has actors.
"""

import sqlite3

from database import change, query
from models.country import Country
from services import messaging_service


def to_country(row: sqlite3.Row) -> Country:
    """Makes an object of the data class Country from a row of the table country."""
    return Country(id=row["country_id"], name=row["name"], code=row["code"])


def report(refused: str | None, operation: str) -> bool:
    """Adds a message if the database has refused the change; returns True if the change has been made."""
    if refused is not None:
        messaging_service.add(f"Country service: {operation} refused - {refused}")
        return False
    return True


def get_countries() -> list[Country]:
    """Returns all the countries, in the order of their keys."""
    rows = query("SELECT * FROM country ORDER BY country_id")
    messaging_service.add("Country service: countries read from the database")
    countries = []
    for row in rows:
        countries.append(to_country(row))
    return countries


def add(country_code: str, country_name: str) -> bool:
    """Adds a new country. The DBMS assigns its country_id."""
    refused = change("INSERT INTO country (code, name) VALUES (?, ?)", (country_code, country_name))
    return report(refused, "add")


def update(country: Country) -> bool:
    """Writes the changed data of the country into the database."""
    refused = change(
        "UPDATE country SET code = ?, name = ? WHERE country_id = ?",
        (country.code, country.name, country.id),
    )
    return report(refused, "update")


def delete(country: Country) -> bool:
    """Removes the country - unless an actor still refers to it."""
    refused = change("DELETE FROM country WHERE country_id = ?", (country.id,))
    return report(refused, "delete")
