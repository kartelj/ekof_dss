# The exercises and the assignment of the lecture on databases

The solutions of the lecture [Introduction to databases and SQL](../../presentations/05-01-databases-sql.md):

| Folder | What it is |
|---|---|
| `exercise-3` | the shopping list, step 01, with a button *Delete* on the page of every item |
| `exercise-4` | the shopping list, step 02, with a page that shows the number of items and the total of every category |
| `film-site` | the assignment: a film site with a database |

Exercises 1 and 2 are done in the console; their solutions are on the slides.

## Running a solution

In the folder of the solution, with the packages of the course installed (the first lecture). The first command makes
the database, so it is needed only once:

```text
cd film-site
python create_database.py
python main.py
```

Then open <http://localhost:8000>. To get the first data back, run `python create_database.py` again.

## The assignment: a film site with a database

The application has one table, `film` (`film_id`, `title`, `year`, `director`), and these addresses:

| Address | Function | What it does |
|---|---|---|
| `GET /` | `index` | shows the films, sorted by year, and their number |
| `GET /films/{film_id}` | `film_detail` | shows one film, or the page of the error |
| `GET /new` | `new_film` | shows the form for a new film |
| `POST /films/add` | `add_film` | checks the values, adds the film, and goes back to `/` |
| `POST /films/{film_id}/delete` | `delete_film` | deletes the film, and goes back to `/` |

How to check it:

- The page `/` shows *Alien* (1979), *Fargo* (1996) and *Amélie* (2001), in this order, and *Number of films: 3*.
- Every title leads to the page of its film. `/films/99` and `/films/abc` show *There is no such film.*
- Add *Heat*, 1995, Michael Mann: it is the second film of the list. Press F5: it is not added again.
- Stop the program, and start it again: *Heat* is still there.
- Add a film without a title, or with the year `abc`: the page of the error says what is wrong.
- Open the page of *Heat*, and press *Delete*: there are three films again.

Its files:

```text
tables.sql                  the table film, and its first three rows
create_database.py          makes films.db from tables.sql
database.py                 two functions: query for SELECT, change for INSERT, UPDATE and DELETE
main.py                     one function for every address, each with its SQL
templates/layout.html       the frame of every page
templates/menu.html         the menu, a part of the layout
templates/index.html        the page /
templates/film_detail.html  the page of one film
templates/new_film.html     the form for a new film
templates/error.html        the page with the message about an error
static/site.css             the style sheet
```
