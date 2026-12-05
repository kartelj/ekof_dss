-- The first rows of the shopping list. The categories come first:
-- an item can refer only to a category that exists.

INSERT INTO category (category_id, name)
VALUES (1, 'school'),
       (2, 'food'),
       (3, 'home');

INSERT INTO item (name, price, category_id)
VALUES ('notebook', 1250, 1),
       ('pen', 120, 1),
       ('backpack', 4500, 1),
       ('milk', 150, 2),
       ('bread', 90, 2),
       ('coffee', 650, 2),
       ('lamp', 2300, 3),
       ('towel', 800, 3);
