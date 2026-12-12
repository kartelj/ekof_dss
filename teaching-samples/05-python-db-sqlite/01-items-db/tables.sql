DROP TABLE IF EXISTS item;

CREATE TABLE item (
    item_id  INTEGER PRIMARY KEY,
    name     TEXT,
    price    INTEGER
);

INSERT INTO item (name, price) VALUES ('notebook', 1250);
INSERT INTO item (name, price) VALUES ('pen', 120);
INSERT INTO item (name, price) VALUES ('backpack', 4500);
INSERT INTO item (name, price) VALUES ('milk', 150);
INSERT INTO item (name, price) VALUES ('bread', 90);
INSERT INTO item (name, price) VALUES ('lamp', 2300);
