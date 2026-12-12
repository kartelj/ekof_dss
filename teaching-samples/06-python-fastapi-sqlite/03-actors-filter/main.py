"""
Step 03: only the actors of one country. The number of the country is in the address: /?country_id=2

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
def index(request: Request, country_id: str = ""):
    chosen = to_number(country_id)  # -1 if no country is chosen
    if chosen < 0:
        actors = database.query("""
            SELECT actor_id, name, born, country_name
            FROM actor
            INNER JOIN country ON country.country_id = actor.country_id
            ORDER BY name
        """)
    else:
        actors = database.query("""
            SELECT actor_id, name, born, country_name
            FROM actor
            INNER JOIN country ON country.country_id = actor.country_id
            WHERE actor.country_id = ?
            ORDER BY name
        """, [chosen])
    countries = database.query("SELECT * FROM country ORDER BY country_name")
    values = {"actors": actors, "countries": countries, "chosen": chosen}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/actors/{actor_id}")
def actor_detail(request: Request, actor_id: str):
    rows = database.query("SELECT * FROM actor WHERE actor_id = ?", [actor_id])
    if len(rows) == 0:
        values = {"message": "There is no such actor."}
        return templates.TemplateResponse(request, "error.html", values)
    countries = database.query("SELECT * FROM country ORDER BY country_name")
    values = {"actor": rows[0], "countries": countries}
    return templates.TemplateResponse(request, "actor_detail.html", values)


@app.get("/new")
def new_actor(request: Request):
    values = {"countries": database.query("SELECT * FROM country ORDER BY country_name")}
    return templates.TemplateResponse(request, "new_actor.html", values)


@app.post("/actors/add")
def add_actor(request: Request, name: str = Form(""), born: str = Form(""), country_id: str = Form("")):
    year = to_number(born)
    if name == "" or year < 0:
        values = {"message": "Type a name, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change("INSERT INTO actor (name, born, country_id) VALUES (?, ?, ?)", [name, year, country_id])
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{actor_id}/save")
def save_actor(
    request: Request, actor_id: str, name: str = Form(""), born: str = Form(""), country_id: str = Form("")
):
    year = to_number(born)
    if name == "" or year < 0:
        values = {"message": "Type a name, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "UPDATE actor SET name = ?, born = ?, country_id = ? WHERE actor_id = ?",
        [name, year, country_id, actor_id],
    )
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{actor_id}/delete")
def delete_actor(actor_id: str):
    database.change("DELETE FROM actor WHERE actor_id = ?", [actor_id])
    return RedirectResponse("/", status_code=303)


@app.get("/countries")
def countries(request: Request):
    rows = database.query("""
        SELECT country_name, COUNT(*) AS number
        FROM actor
        INNER JOIN country ON country.country_id = actor.country_id
        GROUP BY country_name
        ORDER BY country_name
    """)
    values = {"countries": rows}
    return templates.TemplateResponse(request, "countries.html", values)


@app.post("/countries/add")
def add_country(request: Request, country_name: str = Form("")):
    if country_name == "":
        values = {"message": "Type the name of the country."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change("INSERT INTO country (country_name) VALUES (?)", [country_name])
    return RedirectResponse("/new", status_code=303)  # the list of the form has the new country now


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
