from dataclasses import dataclass


@dataclass
class Country:
    """The data about one country: a row of the table country."""

    id: int
    name: str
    code: str
