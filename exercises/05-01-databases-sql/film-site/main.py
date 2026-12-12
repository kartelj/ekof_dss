"""
The assignment: a film site with a database, the table film.

Make the database once, with      python create_database.py
Start the application with        python main.py
and then open                     http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request):
    values = {"films": database.query("SELECT * FROM film ORDER BY year")}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/films/{film_id}")
def film_detail(request: Request, film_id: str):
    rows = database.query("SELECT * FROM film WHERE film_id = ?", [film_id])
    if len(rows) == 0:
        values = {"message": "There is no such film."}
        return templates.TemplateResponse(request, "error.html", values)
    values = {"film": rows[0]}
    return templates.TemplateResponse(request, "film_detail.html", values)


@app.get("/new")
def new_film(request: Request):
    return templates.TemplateResponse(request, "new_film.html")


@app.post("/films/add")
def add_film(request: Request, title: str = Form(""), year: str = Form(""), director: str = Form("")):
    number = to_number(year)
    if title == "" or director == "" or number < 0:
        values = {"message": "Type a title, a director, and a year that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "INSERT INTO film (title, year, director) VALUES (?, ?, ?)",
        [title, number, director],
    )
    return RedirectResponse("/", status_code=303)


@app.post("/films/{film_id}/delete")
def delete_film(film_id: str):
    database.change("DELETE FROM film WHERE film_id = ?", [film_id])
    return RedirectResponse("/", status_code=303)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
