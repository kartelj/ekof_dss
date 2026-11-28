import datetime
from dataclasses import dataclass


@dataclass
class Actor:
    """
    The model: the data that the application keeps about one actor.

    @dataclass makes the class from the list of fields below (see the lecture Introduction to Python).
    """

    id: int
    last_name: str
    first_name: str
    country_code: str
    date_of_birth: datetime.date | None = None
