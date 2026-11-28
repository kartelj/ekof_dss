-- The table of the actors application. Its columns are the fields of the file
-- sample-data/actors.json of module 04; the key actor_id is assigned by the DBMS.

CREATE TABLE actor (
    actor_id       INTEGER PRIMARY KEY,
    first_name     TEXT    NOT NULL,
    last_name      TEXT    NOT NULL,
    country_code   TEXT    NOT NULL,
    date_of_birth  TEXT    NULL        -- a date, as a text in the ISO format: 1943-08-17
);
