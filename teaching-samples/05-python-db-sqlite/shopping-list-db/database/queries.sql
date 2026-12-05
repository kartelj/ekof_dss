-- The queries of the lecture "Introduction to databases and SQL", in its order.
-- Open the database in the console, in the folder shopping-list-db:
--     python -m sqlite3 shopping.db
-- and type (or paste) one statement after the other.

-- SELECT: reading a table
SELECT * FROM category;
SELECT name, price FROM item;

-- WHERE: choosing the rows
SELECT name, price FROM item WHERE price >= 1000;
SELECT name, price FROM item WHERE category_id = 2 AND price < 500;

-- LIKE and ORDER BY
SELECT name FROM item WHERE name LIKE 'b%';
SELECT name, price FROM item ORDER BY price DESC LIMIT 3;

-- counting and summing
SELECT COUNT(*), SUM(price), AVG(price), MIN(price), MAX(price) FROM item;
SELECT SUM(price) FROM item WHERE category_id = 1;

-- INNER JOIN: two tables in one query
SELECT item.name, category.name
FROM item
INNER JOIN category ON category.category_id = item.category_id;

-- GROUP BY: one row for every category
SELECT category.name, COUNT(*), SUM(item.price)
FROM item
INNER JOIN category ON category.category_id = item.category_id
GROUP BY category.name;

-- The statements below change the data. To get the first data back: stop the application,
-- delete shopping.db, and start the application again.

-- UPDATE and DELETE
INSERT INTO item (name, price, category_id) VALUES ('tea', 300, 2);
UPDATE item SET price = 140 WHERE item_id = 2;
DELETE FROM item WHERE item_id = 9;

-- the database guards its rules: each of the last three statements is refused
PRAGMA foreign_keys = ON;
INSERT INTO item (name, price, category_id) VALUES ('ball', 900, 7);
INSERT INTO item (name, category_id) VALUES ('ball', 2);
DELETE FROM category WHERE category_id = 3;
