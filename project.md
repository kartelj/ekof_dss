# The project: My budget

The project of the course brings **40 points**. Everybody makes the same application, and everybody works alone.

*My budget* is a web application that keeps your income and your expenses in a database. It shows all the entries
and how much money is left. You can add an entry, change it, and delete it.

<img src="presentations/images/project-index.png" width="640" alt="The page localhost:8000 of the application My budget: the menu Entries, Categories, A new entry; the income 30000 RSD, the expenses 21800 RSD and the balance 8200 RSD; a drop-down list of the categories with the button Show; and a table of seven entries with the date, the description, the category, the kind and the amount">

You need only what the course has shown: HTML and Bootstrap (module 01), Python (module 02), FastAPI and Jinja2
(module 03), SQL and SQLite (module 05). The closest example is the application of module 06,
[06-python-fastapi-sqlite](teaching-samples/06-python-fastapi-sqlite/): its actors are like your entries, and its
countries are like your categories.

You may copy code from the lectures and from the samples of the course, but not from other students.

## The files

Make a folder `my-budget`. It has the same files as the applications of module 06:

```text
main.py                 the functions of all the pages
database.py             the functions query and change - only the name of the file is new: budget.db
create_database.py      makes budget.db from tables.sql - here too, only the name of the file is new
tables.sql              the two tables and their first rows
templates/              layout.html, menu.html, index.html, new_entry.html, entry_detail.html,
                        categories.html, error.html
README.md               your name, and how the application is started
```

## The parts and their points

Make the parts in this order, and try each of them before you go on with the next one.

| Part | What it is | Points |
|---|---|---|
| 1 | The database | 5 |
| 2 | The frame and the menu | 3 |
| 3 | The list of the entries | 5 |
| 4 | The totals | 4 |
| 5 | A new entry | 7 |
| 6 | A new category | 3 |
| 7 | The page of one entry, and changing it | 5 |
| 8 | Deleting an entry | 2 |
| 9 | The filter | 3 |
| 10 | The page with the categories | 3 |
| | **Together** | **40** |

### Part 1: the database (5 points)

The database has two tables. In `tables.sql` write the statements that make them.

The table `category`:

| Column | Type | What it is | For example |
|---|---|---|---|
| `category_id` | `INTEGER PRIMARY KEY` | the number of the category | 3 |
| `category_name` | `TEXT` | its name | food |
| `kind` | `TEXT` | `income` or `expense` | expense |

The table `entry`:

| Column | Type | What it is | For example |
|---|---|---|---|
| `entry_id` | `INTEGER PRIMARY KEY` | the number of the entry | 5 |
| `date` | `TEXT` | the date, always written as year-month-day | 2026-12-07 |
| `description` | `TEXT` | what the money was for, or where it came from | Cinema |
| `amount` | `INTEGER` | how much, in dinars | 600 |
| `category_id` | `INTEGER REFERENCES category (category_id)` | the category of the entry, a foreign key | 6 |

An amount is never negative. The kind of its category says whether it is an income or an expense.

Below the two tables copy these rows. The pictures and the checks in this document use them:

```sql
INSERT INTO category (category_name, kind) VALUES ('scholarship', 'income');
INSERT INTO category (category_name, kind) VALUES ('salary', 'income');
INSERT INTO category (category_name, kind) VALUES ('food', 'expense');
INSERT INTO category (category_name, kind) VALUES ('rent', 'expense');
INSERT INTO category (category_name, kind) VALUES ('transport', 'expense');
INSERT INTO category (category_name, kind) VALUES ('fun', 'expense');

INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-01', 'Scholarship for December', 22000, 1);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-02', 'Rent for December', 15000, 4);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-03', 'Supermarket', 3200, 3);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-05', 'Train to Novi Sad', 900, 5);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-07', 'Cinema', 600, 6);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-10', 'Work at the weekend', 8000, 2);
INSERT INTO entry (date, description, amount, category_id) VALUES ('2026-12-11', 'Supermarket', 2100, 3);
```

Run `python create_database.py`, and check the database in the console, `python -m sqlite3 budget.db`:

```text
sqlite> SELECT COUNT(*), SUM(amount) FROM entry;
(7, 51800)
```

*Example:* the slide *The two tables, in SQL* of the
[lecture on databases](presentations/05-01-databases-sql.md), and `tables.sql` of `02-actors-countries-db`.

### Part 2: the frame and the menu (3 points)

Every page extends `layout.html`, with the menu in `menu.html`: the name of the application, and the links
*Entries* (`/`), *Categories* (`/categories`) and *A new entry* (`/new`).

For the look use Bootstrap, as in module 06, or a style sheet of your own, as in the lecture on FastAPI.
Your pages do not have to look like the pictures, but they have to show the same data.

*Example:* `layout.html` and `menu.html` of `02-actors-countries-db`.

### Part 3: the list of the entries (5 points)

The page `/`, the function `index`: a table with the date, the description, the category, the kind and the amount of
every entry.

- The newest entry is the first one: `ORDER BY date DESC`.
- The name of the category and its kind are in the other table: `INNER JOIN`.
- The description is a link to the page of the entry, for example `/entries/5`. That page is part 7.

*Example:* the function `index` of `02-actors-countries-db`.

### Part 4: the totals (4 points)

Above the table: the income, the expenses, and the balance (the income minus the expenses).

Calculate them in Python, with a loop over the entries: an amount of the kind `income` is added to the income, every
other one to the expenses. For the first rows the income is 30000, the expenses are 21800, and the balance is 8200.

*Example:* the total of the shopping list, step 03 of the [lecture on FastAPI](presentations/03-01-fastapi-jinja2.md).

### Part 5: a new entry (7 points)

<img src="presentations/images/project-new.png" width="560" alt="The page /new: the form A new entry with the fields Date, Description, Amount and Category and the button Add; below it the form A new category with the fields Name and Kind and the button Add the category">

The page `/new`, the function `new_entry`, shows a form with the fields `date`, `description`, `amount` and
`category_id`.

- The date: `<input type="date" name="date">`. The browser shows a calendar, in the format of your computer, but it
  always sends the date as year-month-day, for example `2026-12-07` - as it is in the table.
- The category is chosen from a drop-down list, made from the rows of the table `category`.

The form is sent with `POST` to `/entries/add`, the function `add_entry`. The function first checks the values: the
date is chosen, the description is not empty, and the amount is a whole number. If something is wrong, it shows the
page `error.html` with a message, and adds nothing:

<img src="presentations/images/project-error.png" width="560" alt="The page of the error: That did not work. Choose a date, type a description, and an amount that is a whole number. Back to the list">

If everything is right, it adds the entry, and goes back to the page `/`.

*Example:* `new_actor` and `add_actor` of `02-actors-countries-db`.

### Part 6: a new category (3 points)

On the page `/new`, below the first form, is a second one: the name of a new category (`category_name`), and its kind
(`kind`), a drop-down list with `expense` and `income`.

It is sent with `POST` to `/categories/add`, the function `add_category`. An empty name gives the page of the error.
Otherwise the function adds the category, and goes back to `/new`, where the new category is now in the drop-down list.

*Example:* `add_country` of `02-actors-countries-db`.

### Part 7: the page of one entry, and changing it (5 points)

<img src="presentations/images/project-entry.png" width="560" alt="The page /entries/5: the heading Cinema, the form with the date 7 December 2026, the description Cinema, the amount 600 and the category fun, the buttons Save and Delete, and the link Back to the list">

The page `/entries/5`, the function `entry_detail`, shows a form that already has the values of the entry. Its category
is already chosen in the list. If there is no entry with that number, it shows the page of the error, with the
message *There is no such entry.*

The form is sent with `POST` to `/entries/5/save`, the function `save_entry`. It checks the values like `add_entry`,
changes the entry with `UPDATE`, and goes back to the page `/`.

*Example:* `actor_detail` and `save_actor` of `02-actors-countries-db`.

### Part 8: deleting an entry (2 points)

On the page of the entry there is also the button *Delete*, in a form of its own. It is sent with `POST` to
`/entries/5/delete`, the function `delete_entry`, which deletes the entry and goes back to the page `/`.

*Example:* `delete_actor` of `02-actors-countries-db`.

### Part 9: the filter (3 points)

<img src="presentations/images/project-filter.png" width="560" alt="The page /?category_id=3: the category food is chosen, the table has two entries, both with the description Supermarket; the income is 0 RSD, the expenses 5300 RSD, the balance -5300 RSD">

On the page `/`, above the table, is a drop-down list with *all the categories* and every category, and the button
*Show*. It is a `GET` form: the address becomes, for example, `/?category_id=3`.

- The table then shows only the entries of that category: `WHERE`.
- The totals are calculated from the entries in the table.
- The chosen category stays chosen in the list.

*Example:* `03-actors-filter`.

### Part 10: the page with the categories (3 points)

<img src="presentations/images/project-categories.png" width="560" alt="The page /categories: a table with the category, the number of its entries and their total: food 2 and 5300 RSD, fun 1 and 600 RSD, rent 1 and 15000 RSD, salary 1 and 8000 RSD, scholarship 1 and 22000 RSD, transport 1 and 900 RSD">

The page `/categories`, the function `categories`: for every category the number of its entries and their total, with
`GROUP BY`. A category without entries is not in this table.

*Example:* `countries` of `02-actors-countries-db`, and the slide *GROUP BY* of the
[lecture on databases](presentations/05-01-databases-sql.md).

## How to check it

Run `python create_database.py`, then `python main.py`, and open `http://localhost:8000`. In this order:

1. The page `/` shows seven entries. The first one is *Supermarket* of 2026-12-11, and the balance is 8200 RSD.
2. Choose the category *food*, and press *Show*: two entries, the expenses are 5300 RSD.
3. Add the entry 2026-12-12, *Birthday present*, 1500, *fun*: it is the first one in the list, and the balance is
   6700 RSD. Press F5: the entry is not added again.
4. Add an entry without a description, and one with the amount `abc`: the page of the error appears, and nothing is added.
5. Add the category *books*, an expense: it is in the drop-down list.
6. Open *Cinema*, change the amount into 800, and save it: the balance is 6500 RSD.
7. Open *Birthday present*, and delete it: the balance is 8000 RSD.
8. `/entries/99` and `/entries/abc` show *There is no such entry.*
9. The page `/categories`: *food* has 2 entries and 5300 RSD, *fun* has 1 entry and 800 RSD.
10. Stop the program with Ctrl+C, and start it again: all the changes are still there.

## What to hand in

The address of your repository on GitHub, with all the files of the folder `my-budget`. The file `budget.db` and the
folder `__pycache__` do not belong there: every computer makes them again.

In `README.md` write your name, and the two commands that start the application:

```text
python create_database.py
python main.py
```

Before you hand it in, download your repository (the green button *Code*, then *Download ZIP*), unzip it into a new
folder, and start the application there. If it works, nothing is missing.
