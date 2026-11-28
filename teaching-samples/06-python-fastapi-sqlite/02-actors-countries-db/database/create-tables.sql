-- The tables of the actors application: a country is stored only once, in the table
-- country, and an actor refers to it through the foreign key country_id.

-- SQLite checks foreign keys only if this is switched on (for every connection).
PRAGMA foreign_keys = ON;

CREATE TABLE country (
    country_id  INTEGER PRIMARY KEY,
    name        TEXT    NOT NULL,
    code        TEXT    NOT NULL,

    -- two countries cannot have the same code
    CONSTRAINT uq_country_code UNIQUE (code)
);

CREATE TABLE actor (
    actor_id       INTEGER PRIMARY KEY,
    first_name     TEXT    NOT NULL,
    last_name      TEXT    NOT NULL,
    country_id     INTEGER NOT NULL,
    date_of_birth  TEXT    NULL,       -- a date, as a text in the ISO format: 1943-08-17

    -- the value of country_id must exist in the table country
    CONSTRAINT fk_actor_country FOREIGN KEY (country_id) REFERENCES country (country_id)
);
