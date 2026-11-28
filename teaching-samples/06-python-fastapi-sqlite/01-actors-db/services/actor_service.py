"""
The actor service: the functions that a page calls when it needs actors.

The actors are kept in the table actor of the database actors.db (see database.py).
Every function sends SQL statements to the database: the application keeps no actors
of its own, and the changes survive a restart of the application.

Compare this file with services/actor_service.py of module 04: the functions have the
same names and parameters - only update() is new - so the pages hardly had to change.
"""

import datetime
import sqlite3

from database import change, query
from models.actor import Actor
from services import messaging_service


def to_actor(row: sqlite3.Row) -> Actor:
    """Makes an object of the data class Actor from a row of the table actor."""
    date_of_birth = None
    if row["date_of_birth"] is not None:
        # SQLite keeps a date as a text: "1943-08-17"
        date_of_birth = datetime.date.fromisoformat(row["date_of_birth"])
    return Actor(
        id=row["actor_id"],
        first_name=row["first_name"],
        last_name=row["last_name"],
        country_code=row["country_code"],
        date_of_birth=date_of_birth,
    )


def to_actors(rows: list[sqlite3.Row]) -> list[Actor]:
    """Makes a list of actors from the rows of a query."""
    actors = []
    for row in rows:
        actors.append(to_actor(row))
    return actors


def get_actors() -> list[Actor]:
    """Returns all the actors, in the order of their keys."""
    rows = query("SELECT * FROM actor ORDER BY actor_id")
    messaging_service.add("Actor service: actors read from the database")
    return to_actors(rows)


def add(first_name: str, last_name: str, country: str) -> None:
    """Adds a new actor. The DBMS assigns its actor_id."""
    refused = change(
        "INSERT INTO actor (first_name, last_name, country_code) VALUES (?, ?, ?)",
        (first_name, last_name, country),
    )
    if refused is not None:
        messaging_service.add(f"Actor service: the actor was not added - {refused}")


def update(actor: Actor) -> None:
    """Writes the changed data of the actor into the database."""
    # a date goes into the database as a text in the ISO format, like the dates of insert-data.sql
    date_of_birth = actor.date_of_birth.isoformat() if actor.date_of_birth is not None else None
    refused = change(
        "UPDATE actor SET first_name = ?, last_name = ?, country_code = ?, date_of_birth = ? WHERE actor_id = ?",
        (actor.first_name, actor.last_name, actor.country_code, date_of_birth, actor.id),
    )
    if refused is not None:
        messaging_service.add(f"Actor service: the actor was not saved - {refused}")


def delete(actor: Actor) -> None:
    """Removes the actor from the database."""
    change("DELETE FROM actor WHERE actor_id = ?", (actor.id,))


def search(fn: str, ln: str, c: str) -> list[Actor]:
    """
    Returns the actors whose first name contains fn,
    or whose last name contains ln, or whose country contains c.
    """
    # LIKE '%tom%' finds tom anywhere in the text; in SQLite it does not distinguish TOM and tom
    rows = query(
        "SELECT * FROM actor WHERE first_name LIKE ? OR last_name LIKE ? OR country_code LIKE ? ORDER BY actor_id",
        (f"%{fn}%", f"%{ln}%", f"%{c}%"),
    )
    return to_actors(rows)
