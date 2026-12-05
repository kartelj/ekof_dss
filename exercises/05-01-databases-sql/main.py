"""
A small film site, with its films in a database - the solution of the assignment of the lecture
"Introduction to databases and SQL".

The films are kept in the table film of the SQLite file films.db. The first start makes the file
from the scripts of the folder database; to start again with the first films, stop the application
and delete films.db.

Start the application with      python main.py
and then open                   http://localhost:8000
"""

from pathlib import Path
from typing import Annotated

import uvicorn
from fastapi import FastAPI, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent

app = FastAPI(title="Films")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

# files that are sent to the browser unchanged (the style sheet)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

database.create_database()  # at the first start: makes films.db


@app.get("/")
def home(request: Request):
    rows = database.query("SELECT COUNT(*) AS count FROM film")
    return templates.TemplateResponse(request, "index.html", {"count": rows[0]["count"]})


@app.get("/films")
def film_list(request: Request):
    films = database.query("SELECT film_id, title, year FROM film ORDER BY year")
    return templates.TemplateResponse(request, "films.html", {"films": films})


@app.get("/films/add")
def add_form(request: Request):
    """Shows the empty form. This route is written before /films/{film_id}, which would take "add" too."""
    return templates.TemplateResponse(request, "add_film.html", {})


@app.post("/films/add")
def add_film(
    title: Annotated[str, Form()],
    year: Annotated[int, Form()],
    director: Annotated[str, Form()] = "",
):
    """Executed when the form is sent: adds the film, and sends the browser to the list (Post/Redirect/Get)."""
    database.change(
        "INSERT INTO film (title, year, director) VALUES (?, ?, ?)",
        (title, year, director),
    )
    return RedirectResponse("/films", status_code=status.HTTP_303_SEE_OTHER)


@app.get("/films/{film_id}")
def film_detail(request: Request, film_id: int):
    """The details of one film; film_id is its primary key."""
    rows = database.query("SELECT title, year, director FROM film WHERE film_id = ?", (film_id,))
    if len(rows) == 0:
        raise HTTPException(status_code=404, detail="Film not found")
    return templates.TemplateResponse(request, "film_detail.html", {"film": rows[0]})


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
