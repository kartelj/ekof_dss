from dataclasses import dataclass


@dataclass
class Actor:
    """
    A data class describes the data that all the objects of one kind have.
    Every actor (an object of the class Actor) has a first name, a last name and an IMDB mark.
    """

    first_name: str = ""
    last_name: str = ""
    imdb_mark: float = 0
