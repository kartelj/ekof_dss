"""
The actor service: the functions that a page calls when it needs actors.

The actors are read from the file sample-data/actors.json and kept in the memory of the
application, in the variable _actors of this module - so every page works with the same list.
The file itself is never changed: new actors live only in memory, and they are gone when
the application is restarted. A page does not need to know where the actors come from:
it only calls the functions of this module.
"""

import datetime
import json
from pathlib import Path

from models.actor import Actor
from services import messaging_service

# the file with the actors: in the folder sample-data of the application (the folder above services)
ACTORS_FILE = Path(__file__).parent.parent / "sample-data" / "actors.json"

# the actors of the application; None means that the file has not been read yet
# (the underscore at the beginning of the name: only the functions of this module use it)
_actors: list[Actor] | None = None


def get_actors(reload: bool = False) -> list[Actor]:
    """Returns all the actors. With reload=True they are read from the file again."""
    global _actors  # the function assigns to the variable of the module
    if _actors is None or reload:
        text = ACTORS_FILE.read_text(encoding="utf-8")
        _actors = []
        for item in json.loads(text):
            actor = Actor(
                id=item["id"],
                first_name=item["first_name"],
                last_name=item["last_name"],
                country_code=item["country_code"],
                date_of_birth=datetime.date.fromisoformat(item["date_of_birth"]),
            )
            _actors.append(actor)
        messaging_service.add("Actor service: actors reloaded")
    else:
        messaging_service.add("Actor service: actors already loaded")
    return _actors


def add(first_name: str, last_name: str, country: str) -> list[Actor]:
    """Adds a new actor, and returns all the actors."""
    actors = get_actors()

    # the new actor gets the id that is by one greater than the greatest id in the list
    new_id = max((actor.id for actor in actors), default=0) + 1
    new_actor = Actor(
        id=new_id,
        first_name=first_name,
        last_name=last_name,
        country_code=country,
    )
    actors.append(new_actor)
    return actors


def delete(actor: Actor) -> list[Actor]:
    """Removes the actor, and returns the remaining actors."""
    actors = get_actors()
    actors.remove(actor)
    return actors


def search(fn: str, ln: str, c: str) -> list[Actor]:
    """
    Returns the actors whose first name contains fn,
    or whose last name contains ln, or whose country contains c.
    """
    result = []
    for actor in get_actors():
        # lower() makes the comparison independent of upper and lower case letters
        if (
            fn.lower() in actor.first_name.lower()
            or ln.lower() in actor.last_name.lower()
            or c.lower() in actor.country_code.lower()
        ):
            result.append(actor)
    return result
