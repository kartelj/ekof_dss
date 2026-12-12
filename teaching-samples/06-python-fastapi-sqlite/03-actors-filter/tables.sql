DROP TABLE IF EXISTS actor;
DROP TABLE IF EXISTS country;

CREATE TABLE country (
    country_id    INTEGER PRIMARY KEY,
    country_name  TEXT
);

CREATE TABLE actor (
    actor_id    INTEGER PRIMARY KEY,
    name        TEXT,
    born        INTEGER,
    country_id  INTEGER REFERENCES country (country_id)
);

INSERT INTO country (country_name) VALUES ('Serbia');
INSERT INTO country (country_name) VALUES ('USA');
INSERT INTO country (country_name) VALUES ('Australia');
INSERT INTO country (country_name) VALUES ('Italy');

INSERT INTO actor (name, born, country_id) VALUES ('Bata Živojinović', 1933, 1);
INSERT INTO actor (name, born, country_id) VALUES ('Milena Dravić', 1940, 1);
INSERT INTO actor (name, born, country_id) VALUES ('Julia Roberts', 1967, 2);
INSERT INTO actor (name, born, country_id) VALUES ('Robert De Niro', 1943, 2);
INSERT INTO actor (name, born, country_id) VALUES ('Al Pacino', 1940, 2);
INSERT INTO actor (name, born, country_id) VALUES ('Tom Hanks', 1956, 2);
INSERT INTO actor (name, born, country_id) VALUES ('Nicole Kidman', 1967, 3);
INSERT INTO actor (name, born, country_id) VALUES ('Sophia Loren', 1934, 4);
