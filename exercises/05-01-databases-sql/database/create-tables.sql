-- The table of the film site.

CREATE TABLE film (
    film_id   INTEGER PRIMARY KEY,
    title     TEXT    NOT NULL,
    year      INTEGER NOT NULL,
    director  TEXT    NULL
);
