"""
The actor service: the functions that a page calls when it needs actors.

The actors are kept in the table actor of the database actors.db (see database.py).
An actor refers to its country by country_id; when the actors are read, a join adds
the code and the name of the country.

The functions that change the data return True if the change has been made, and False
if the database has refused it - the reason is added to the messages.
"""

import datetime
import sqlite3

from database import change, query
from models.actor import Actor
from services import messaging_service

# every actor, with the code and the name of its country
SELECT_ACTORS = """
    SELECT a.actor_id, a.first_name, a.last_name, a.date_of_birth,
           c.country_id, c.code AS country_code, c.name AS country_name
    FROM actor AS a INNER JOIN country AS c ON c.country_id = a.country_id
"""


def to_actor(row: sqlite3.Row) -> Actor:
    """Makes an object of the data class Actor from a row of the query SELECT_ACTORS."""
    date_of_birth = None
    if row["date_of_birth"] is not None:
        # SQLite keeps a date as a text: "1943-08-17"
        date_of_birth = datetime.date.fromisoformat(row["date_of_birth"])
    return Actor(
        id=row["actor_id"],
        first_name=row["first_name"],
        last_name=row["last_name"],
        country_id=row["country_id"],
        country_code=row["country_code"],
        country_name=row["country_name"],
        date_of_birth=date_of_birth,
    )


def to_actors(rows: list[sqlite3.Row]) -> list[Actor]:
    """Makes a list of actors from the rows of a query."""
    actors = []
    for row in rows:
        actors.append(to_actor(row))
    return actors


def report(refused: str | None, operation: str) -> bool:
    """Adds a message if the database has refused the change; returns True if the change has been made."""
    if refused is not None:
        messaging_service.add(f"Actor service: {operation} refused - {refused}")
        return False
    return True


def get_actors() -> list[Actor]:
    """Returns all the actors, in the order of their keys."""
    rows = query(SELECT_ACTORS + " ORDER BY a.actor_id")
    messaging_service.add("Actor service: actors read from the database")
    return to_actors(rows)


def add(first_name: str, last_name: str, country_id: int) -> bool:
    """Adds a new actor. The DBMS assigns its actor_id."""
    refused = change(
        "INSERT INTO actor (first_name, last_name, country_id) VALUES (?, ?, ?)",
        (first_name, last_name, country_id),
    )
    return report(refused, "add")


def update(actor: Actor) -> bool:
    """Writes the changed data of the actor into the database."""
    # a date goes into the database as a text in the ISO format, like the dates of insert-data.sql
    date_of_birth = actor.date_of_birth.isoformat() if actor.date_of_birth is not None else None
    refused = change(
        "UPDATE actor SET first_name = ?, last_name = ?, country_id = ?, date_of_birth = ? WHERE actor_id = ?",
        (actor.first_name, actor.last_name, actor.country_id, date_of_birth, actor.id),
    )
    return report(refused, "update")


def delete(actor: Actor) -> bool:
    """Removes the actor from the database."""
    refused = change("DELETE FROM actor WHERE actor_id = ?", (actor.id,))
    return report(refused, "delete")


def search(fn: str, ln: str, c: str) -> list[Actor]:
    """
    Returns the actors whose first name contains fn,
    or whose last name contains ln, or whose country code contains c.
    """
    # LIKE '%tom%' finds tom anywhere in the text; in SQLite it does not distinguish TOM and tom
    rows = query(
        SELECT_ACTORS + " WHERE a.first_name LIKE ? OR a.last_name LIKE ? OR c.code LIKE ? ORDER BY a.actor_id",
        (f"%{fn}%", f"%{ln}%", f"%{c}%"),
    )
    return to_actors(rows)
