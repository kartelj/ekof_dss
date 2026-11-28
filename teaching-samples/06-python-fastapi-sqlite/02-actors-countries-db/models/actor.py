import datetime
from dataclasses import dataclass


@dataclass
class Actor:
    """
    The data about one actor, as the actor service reads them from the database:
    the row of the table actor, together with the code and the name of its country.
    """

    id: int
    last_name: str
    first_name: str
    country_id: int
    country_code: str
    country_name: str
    date_of_birth: datetime.date | None = None
