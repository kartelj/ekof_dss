# The project: My budget

The project of the course brings **40 points**. Everybody makes the same application, and everybody works alone.

*My budget* is a web application that keeps your income and your expenses in a database. It shows all the entries
and how much money is left. You can add an entry, change it, and delete it.

This document says **what** the application does. **How** to make it, you decide: the tables of the database, the
addresses of the pages, the functions and the templates are your own design.

## How the application works

Every page has the same menu. It leads to the list of the entries, to the categories, and to the page for a new entry.

### The list of the entries

<img src="presentations/images/project-index.png" width="640" alt="The first page of the application My budget: the menu Entries, Categories, A new entry; the income 30000 RSD, the expenses 21800 RSD and the balance 8200 RSD; a drop-down list of the categories with the button Show; and a table of seven entries with the date, the description, the category, the kind and the amount">

The first page shows all the entries, the newest one first. An entry has a date, a description, a category, and an
amount in dinars. Every category is either an income or an expense: the salary is an income, food is an expense.

Above the list are the income, the expenses, and the balance: the income minus the expenses.

### The entries of one category

<img src="presentations/images/project-filter.png" width="560" alt="The first page with the category food chosen: the table has two entries, both with the description Supermarket; the income is 0 RSD, the expenses 5300 RSD, the balance -5300 RSD">

The user can choose a category. The page then shows only its entries, and the income, the expenses and the balance of
those entries.

### A new entry

<img src="presentations/images/project-new.png" width="560" alt="The form A new entry with the fields Date, Description, Amount and Category and the button Add; below it the form A new category with the fields Name and Kind and the button Add the category">

The category of the new entry is chosen from a list. When the entry is added, the user is back on the first page.

A category that is missing can be added on the same page: its name, and whether it is an income or an expense. After
that it is in the list of the categories.

<img src="presentations/images/project-error.png" width="560" alt="The message: That did not work. Choose a date, type a description, and an amount that is a whole number. Back to the list">

An entry must have a date, a description, and an amount that is a whole number, zero or more. A category must have a
name. If something is wrong, nothing is added, and a message says what has to be typed.

### The page of one entry

<img src="presentations/images/project-entry.png" width="560" alt="The page of the entry Cinema: the form with the date 7 December 2026, the description Cinema, the amount 600 and the category fun, the buttons Save and Delete, and the link Back to the list">

A click on the description of an entry opens its page. There the user can change the entry, or delete it. A change is
checked in the same way as a new entry. If there is no such entry, a message says so.

### The categories

<img src="presentations/images/project-categories.png" width="560" alt="The page Categories: a table with the category, the number of its entries and their total: food 2 and 5300 RSD, fun 1 and 600 RSD, rent 1 and 15000 RSD, salary 1 and 8000 RSD, scholarship 1 and 22000 RSD, transport 1 and 900 RSD">

This page shows how many entries every category has, and their total.

## The first entries

At the beginning the database has these seven entries. The pictures show them, and the checks below start from them.

| Date | Description | Category | Kind | Amount |
|---|---|---|---|---|
| 2026-12-01 | Scholarship for December | scholarship | income | 22000 |
| 2026-12-02 | Rent for December | rent | expense | 15000 |
| 2026-12-03 | Supermarket | food | expense | 3200 |
| 2026-12-05 | Train to Novi Sad | transport | expense | 900 |
| 2026-12-07 | Cinema | fun | expense | 600 |
| 2026-12-10 | Work at the weekend | salary | income | 8000 |
| 2026-12-11 | Supermarket | food | expense | 2100 |

## The rules

- The application is made with FastAPI, Jinja2 and SQLite, as in the lectures.
- Your pages must show and do the same as the pages in the pictures. Their look and their addresses can be different.
- You may copy code from the lectures and from the samples of the course, but not from other students.
- Only one thing was not shown in the course, the field for a date: `<input type="date">`. The browser shows a calendar,
  and sends the date as a text, for example `2026-12-07`.

## The points

| What is graded | Points |
|---|---|
| The database: your own tables, with the first entries in them | 5 |
| The menu and the look of the pages | 3 |
| The list of the entries | 5 |
| The income, the expenses and the balance | 4 |
| A new entry, with the check of the values | 7 |
| A new category | 3 |
| The page of one entry, and changing it | 5 |
| Deleting an entry | 2 |
| The entries of one category | 3 |
| The page with the categories | 3 |
| **Together** | **40** |

## How to check it

Begin with the first entries in the database, and go through these steps in this order:

1. The list has seven entries. The first one is *Supermarket* of 2026-12-11, and the balance is 8200 RSD.
2. Choose the category *food*: the list has two entries, and the expenses are 5300 RSD.
3. Add the entry 2026-12-12, *Birthday present*, 1500, *fun*: it is the first one in the list, and the balance is
   6700 RSD. Press F5: the entry is not added again.
4. Add an entry without a description, and one with the amount `abc`: a message appears, and nothing is added.
5. Add the category *books*, an expense: it can be chosen for a new entry.
6. Open *Cinema*, change the amount into 800, and save it: the balance is 6500 RSD.
7. Open *Birthday present*, and delete it: the balance is 8000 RSD.
8. Type the address of an entry that does not exist (in the pictures it would be `/entries/99`): a message says that
   there is no such entry.
9. Open the page with the categories: *food* has 2 entries and 5300 RSD, *fun* has 1 entry and 800 RSD.
10. Stop the program, and start it again: all the changes are still there.

## What to hand in

The address of your repository on GitHub. In its `README.md` write your name, and the commands that make the database
and start the application. The file of the database and the folder `__pycache__` do not belong in the repository: every
computer makes them again.

Before you hand it in, download your repository (the green button *Code*, then *Download ZIP*), unzip it into a new
folder, and start the application there. If it works, nothing is missing.
