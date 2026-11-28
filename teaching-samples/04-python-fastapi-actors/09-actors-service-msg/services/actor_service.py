"""
The actor service: the functions that a page calls when it needs actors.

The actors are read from the file sample-data/actors.json the first time they are needed,
and kept in the variable _actors of this module - so every page works with the same list.
A page does not need to know where the actors come from: it only calls get_actors().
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


def get_actors() -> list[Actor]:
    """Returns all the actors. The file is read only the first time; after that the same list is returned."""
    global _actors  # the function assigns to the variable of the module
    if _actors is None:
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
        messaging_service.add("Actor service: actors fetched")
    return _actors
