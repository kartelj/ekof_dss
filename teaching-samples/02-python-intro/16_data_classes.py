"""
Data classes: a record with named fields, its objects, and a list of objects.

    python 16_data_classes.py
"""

from dataclasses import dataclass


@dataclass
class Actor:
    first_name: str
    last_name: str
    imdb_mark: float = 0.0


star = Actor("John", "Goodman", 9.7)                                    # in the order of the fields
other = Actor(last_name="De Niro", first_name="Robert", imdb_mark=9.4)  # by name, in any order

print(other.first_name)                          # Robert    a field is read with a dot ...
other.imdb_mark = 9.5                            # ... and changed
print(other)                                     # Actor(first_name='Robert', last_name='De Niro', imdb_mark=9.5)
print(star == Actor("John", "Goodman", 9.7))     # True      the fields are compared

film_crew = [
    Actor("John", "Goodman", 9.7),
    Actor("Robert", "De Niro", 9.4),
    Actor("Kevin", "Spacey", 9.6),
    Actor("Franco", "Nero", 9.9),
]

total = 0
for actor in film_crew:
    total += actor.imdb_mark
print(f"The average: {total / len(film_crew):.2f}")      # The average: 9.65


def find_actor(actors: list[Actor], last_name: str) -> Actor | None:
    """Returns the actor with the given last name, or None if there is no such actor."""
    for actor in actors:
        if actor.last_name == last_name:
            return actor
    return None


print(find_actor(film_crew, "Nero"))             # Actor(first_name='Franco', last_name='Nero', imdb_mark=9.9)
print(find_actor(film_crew, "Pacino"))           # None

# A wrong name of a field is an error at once. Remove the # and run the program again:
# Actor(frist_name="Kevin", last_name="Spacey")
