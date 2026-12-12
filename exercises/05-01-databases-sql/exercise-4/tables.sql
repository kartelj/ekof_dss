DROP TABLE IF EXISTS item;
DROP TABLE IF EXISTS category;

CREATE TABLE category (
    category_id    INTEGER PRIMARY KEY,
    category_name  TEXT
);

CREATE TABLE item (
    item_id      INTEGER PRIMARY KEY,
    name         TEXT,
    price        INTEGER,
    category_id  INTEGER REFERENCES category (category_id)
);

INSERT INTO category (category_name) VALUES ('school');
INSERT INTO category (category_name) VALUES ('food');
INSERT INTO category (category_name) VALUES ('home');

INSERT INTO item (name, price, category_id) VALUES ('notebook', 1250, 1);
INSERT INTO item (name, price, category_id) VALUES ('pen', 120, 1);
INSERT INTO item (name, price, category_id) VALUES ('backpack', 4500, 1);
INSERT INTO item (name, price, category_id) VALUES ('milk', 150, 2);
INSERT INTO item (name, price, category_id) VALUES ('bread', 90, 2);
INSERT INTO item (name, price, category_id) VALUES ('lamp', 2300, 3);
