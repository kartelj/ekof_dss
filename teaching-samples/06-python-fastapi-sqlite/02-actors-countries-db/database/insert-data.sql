PRAGMA foreign_keys = ON;

-- The rows of country must exist before the actors that refer to them.

INSERT INTO country (country_id, name, code)
VALUES (1, 'United States of America', 'US'),
       (2, 'Serbia', 'RS'),
       (3, 'Australia', 'AU'),
       (4, 'Italy', 'IT'),                   -- no actor from this country yet
       (5, 'France', 'FR');                  -- no actor from this country yet

INSERT INTO actor (first_name, last_name, country_id, date_of_birth)
VALUES ('Bata', 'Živojinović', 2, '1933-06-05'),
       ('Julia', 'Roberts', 1, '1967-10-28'),
       ('Robert', 'De Niro', 1, '1943-08-17'),
       ('Al', 'Pacino', 1, '1940-04-25'),
       ('Tom', 'Cruise', 1, '1962-07-03'),
       ('Morgan', 'Freeman', 1, '1937-06-01'),
       ('Robert', 'Downey Jr.', 1, '1965-04-04'),
       ('Brad', 'Pitt', 1, '1963-12-18'),
       ('Tom', 'Hanks', 1, '1956-07-09'),
       ('Jack', 'Nicholson', 1, '1937-04-22'),
       ('Nicole', 'Kidman', 3, '1967-06-20'),
       ('Harrison', 'Ford', 1, '1942-07-13'),
       ('Denzel', 'Washington', 1, '1954-12-28');
