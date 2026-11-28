-- The first actors: the same as in the file sample-data/actors.json of module 04.
-- The DBMS gives them the keys 1, 2, 3 ... in this order.

INSERT INTO actor (first_name, last_name, country_code, date_of_birth)
VALUES ('Bata', 'Živojinović', 'RS', '1933-06-05'),
       ('Julia', 'Roberts', 'US', '1967-10-28'),
       ('Robert', 'De Niro', 'US', '1943-08-17'),
       ('Al', 'Pacino', 'US', '1940-04-25'),
       ('Tom', 'Cruise', 'US', '1962-07-03'),
       ('Morgan', 'Freeman', 'US', '1937-06-01'),
       ('Robert', 'Downey Jr.', 'US', '1965-04-04'),
       ('Brad', 'Pitt', 'US', '1963-12-18'),
       ('Tom', 'Hanks', 'US', '1956-07-09'),
       ('Jack', 'Nicholson', 'US', '1937-04-22'),
       ('Nicole', 'Kidman', 'AU', '1967-06-20'),
       ('Harrison', 'Ford', 'US', '1942-07-13'),
       ('Denzel', 'Washington', 'US', '1954-12-28');
