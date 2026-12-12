DROP TABLE IF EXISTS film;

CREATE TABLE film (
    film_id   INTEGER PRIMARY KEY,
    title     TEXT,
    year      INTEGER,
    director  TEXT
);

INSERT INTO film (title, year, director) VALUES ('Fargo', 1996, 'Joel Coen');
INSERT INTO film (title, year, director) VALUES ('Amélie', 2001, 'Jean-Pierre Jeunet');
INSERT INTO film (title, year, director) VALUES ('Alien', 1979, 'Ridley Scott');
