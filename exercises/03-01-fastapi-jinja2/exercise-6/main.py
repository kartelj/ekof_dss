"""
Exercise 6: a POST form that adds a film to the list.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "My site"
films = [
    {"title": "Fargo", "year": 1996},
    {"title": "Amélie", "year": 2001},
    {"title": "Heat", "year": 1995},
]
author = "Ana"


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request):
    values = {"title": title, "films": films}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/films/{number}")
def film_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(films):
        values = {"message": "There is no such film."}
        return templates.TemplateResponse(request, "error.html", values)
    values = {"film": films[position]}
    return templates.TemplateResponse(request, "film_detail.html", values)


@app.post("/films/add")
def add_film(request: Request, title: str = Form(""), year: str = Form("")):
    global films
    number = to_number(year)
    if title == "" or number < 0:
        values = {"message": "Type a title, and a year that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    films.append({"title": title, "year": number})
    return RedirectResponse("/", status_code=303)


@app.get("/converter")
def converter(request: Request, amount: str = ""):
    message = ""
    if amount != "":
        number = to_number(amount)
        if number < 0:
            message = "Type a whole number."
        else:
            message = f"{number} EUR is {number * 117} RSD."
    values = {"amount": amount, "message": message}
    return templates.TemplateResponse(request, "converter.html", values)


@app.get("/about")
def about(request: Request):
    values = {"author": author}
    return templates.TemplateResponse(request, "about.html", values)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
