-- The tables of the shopping list. Every item belongs to a category: the name of a category
-- is stored only once, in the table category, and an item refers to it by its category_id.

CREATE TABLE category (
    category_id  INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL
);

CREATE TABLE item (
    item_id      INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL,
    price        INTEGER NOT NULL,
    category_id  INTEGER NOT NULL REFERENCES category (category_id)
);
