DROP TABLE IF EXISTS actor;

CREATE TABLE actor (
    actor_id  INTEGER PRIMARY KEY,
    name      TEXT,
    country   TEXT,
    born      INTEGER
);

INSERT INTO actor (name, country, born) VALUES ('Bata Živojinović', 'Serbia', 1933);
INSERT INTO actor (name, country, born) VALUES ('Milena Dravić', 'Serbia', 1940);
INSERT INTO actor (name, country, born) VALUES ('Julia Roberts', 'USA', 1967);
INSERT INTO actor (name, country, born) VALUES ('Robert De Niro', 'USA', 1943);
INSERT INTO actor (name, country, born) VALUES ('Al Pacino', 'USA', 1940);
INSERT INTO actor (name, country, born) VALUES ('Tom Hanks', 'USA', 1956);
INSERT INTO actor (name, country, born) VALUES ('Nicole Kidman', 'Australia', 1967);
INSERT INTO actor (name, country, born) VALUES ('Sophia Loren', 'Italy', 1934);
