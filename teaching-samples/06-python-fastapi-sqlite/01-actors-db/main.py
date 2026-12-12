"""
Step 01: the actors are in a database, in the table actor.

Make the database once, with      python create_database.py
Start the application with        python main.py
and then open                     http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request):
    values = {"actors": database.query("SELECT * FROM actor ORDER BY name")}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/actors/{actor_id}")
def actor_detail(request: Request, actor_id: str):
    rows = database.query("SELECT * FROM actor WHERE actor_id = ?", [actor_id])
    if len(rows) == 0:
        values = {"message": "There is no such actor."}
        return templates.TemplateResponse(request, "error.html", values)
    values = {"actor": rows[0]}
    return templates.TemplateResponse(request, "actor_detail.html", values)


@app.get("/new")
def new_actor(request: Request):
    return templates.TemplateResponse(request, "new_actor.html")


@app.post("/actors/add")
def add_actor(request: Request, name: str = Form(""), country: str = Form(""), born: str = Form("")):
    year = to_number(born)
    if name == "" or country == "" or year < 0:
        values = {"message": "Type a name, a country, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change("INSERT INTO actor (name, country, born) VALUES (?, ?, ?)", [name, country, year])
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{actor_id}/save")
def save_actor(
    request: Request, actor_id: str, name: str = Form(""), country: str = Form(""), born: str = Form("")
):
    year = to_number(born)
    if name == "" or country == "" or year < 0:
        values = {"message": "Type a name, a country, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "UPDATE actor SET name = ?, country = ?, born = ? WHERE actor_id = ?",
        [name, country, year, actor_id],
    )
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{actor_id}/delete")
def delete_actor(actor_id: str):
    database.change("DELETE FROM actor WHERE actor_id = ?", [actor_id])
    return RedirectResponse("/", status_code=303)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
