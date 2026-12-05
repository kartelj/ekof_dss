# Assignment: the film site, with a database

The solution of the assignment of the lecture
[Introduction to databases and SQL](../../presentations/05-01-databases-sql.md).

The task in brief: the film site of the assignment of the lecture on FastAPI
([03-01-fastapi-jinja2](../03-01-fastapi-jinja2/)) keeps its films in a SQLite database instead of a global list:

- `database/create-tables.sql`: the table `film` (`film_id`, `title`, `year`, `director`), and
  `database/insert-data.sql`: three films;
- `database.py`: as in the shopping list of the lecture, with the file `films.db`;
- the page `/`: the number of films, with `COUNT(*)`;
- the page `/films`: the films sorted by year, every title a link to the page of its film;
- the page `/films/{film_id}`: one film, found by its primary key - or `404 Not Found`;
- the page `/films/add`: a POST form; the film is added with an `INSERT`, then Post/Redirect/Get.

## Running it

In the folder of the solution, with the packages of the course installed (the first lecture):

```text
python main.py
```

Then open <http://localhost:8000>. The first start makes the file `films.db`. To start again with the three films
of the beginning, stop the application and delete `films.db`.

## How to check it

- The home page says that there are 3 films; the list is sorted by year.
- Add the film *Heat*, 1995, Michael Mann: it is the first film of the list, and its page is `/films/4`.
- Stop the program and start it again: *Heat* is still there.
- `/films/99` answers `{"detail":"Film not found"}` (404).
- In the console, `python -m sqlite3 films.db`: `SELECT * FROM film;` shows the same films as the page.

## Files

```text
main.py                          the application: all the routes, with their SQL
database.py                      the connection to films.db: create_database(), query(), change()
database/create-tables.sql       the table film
database/insert-data.sql         the first three films
templates/layout.html            the frame of every page
templates/components/film.html   the component FilmItem
templates/index.html             /
templates/films.html             /films
templates/film_detail.html       /films/{film_id}
templates/add_film.html          /films/add
static/css/site.css              the style sheet
```
