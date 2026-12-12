"""
Step 05: deleting an actor. The page of the actor has a form with only a button.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages

actors = [  # a list of dictionaries: one dictionary for every actor
    {"name": "Bata Živojinović", "country": "Serbia", "born": 1933},
    {"name": "Milena Dravić", "country": "Serbia", "born": 1940},
    {"name": "Julia Roberts", "country": "USA", "born": 1967},
    {"name": "Robert De Niro", "country": "USA", "born": 1943},
    {"name": "Al Pacino", "country": "USA", "born": 1940},
    {"name": "Tom Hanks", "country": "USA", "born": 1956},
    {"name": "Nicole Kidman", "country": "Australia", "born": 1967},
    {"name": "Sophia Loren", "country": "Italy", "born": 1934},
]


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request):
    values = {"actors": actors}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/actors/{number}")
def actor_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(actors):
        values = {"message": "There is no such actor."}
        return templates.TemplateResponse(request, "error.html", values)
    values = {"actor": actors[position], "position": position}
    return templates.TemplateResponse(request, "actor_detail.html", values)


@app.get("/new")
def new_actor(request: Request):
    return templates.TemplateResponse(request, "new_actor.html")


@app.post("/actors/add")
def add_actor(request: Request, name: str = Form(""), country: str = Form(""), born: str = Form("")):
    global actors
    year = to_number(born)
    if name == "" or country == "" or year < 0:
        values = {"message": "Type a name, a country, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    actors.append({"name": name, "country": country, "born": year})
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{number}/save")
def save_actor(
    request: Request, number: str, name: str = Form(""), country: str = Form(""), born: str = Form("")
):
    global actors
    position = to_number(number)
    if position < 0 or position >= len(actors):
        values = {"message": "There is no such actor."}
        return templates.TemplateResponse(request, "error.html", values)
    year = to_number(born)
    if name == "" or country == "" or year < 0:
        values = {"message": "Type a name, a country, and a year of birth that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    actors[position] = {"name": name, "country": country, "born": year}
    return RedirectResponse("/", status_code=303)


@app.post("/actors/{number}/delete")
def delete_actor(request: Request, number: str):
    global actors
    position = to_number(number)
    if position < 0 or position >= len(actors):
        values = {"message": "There is no such actor."}
        return templates.TemplateResponse(request, "error.html", values)
    actors.pop(position)  # takes the actor at this position out of the list
    return RedirectResponse("/", status_code=303)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
