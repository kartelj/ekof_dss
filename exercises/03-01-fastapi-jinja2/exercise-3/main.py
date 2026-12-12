"""
Exercise 3: a layout, a menu, and a style sheet.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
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


@app.get("/")
def index(request: Request):
    values = {"title": title, "films": films}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    values = {"author": author}
    return templates.TemplateResponse(request, "about.html", values)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
