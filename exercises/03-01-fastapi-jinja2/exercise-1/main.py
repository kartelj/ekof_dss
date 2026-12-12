"""
Exercise 1: the first application. Every function sends values to its template.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages

title = "My site"
film = {"title": "Fargo", "year": 1996}
author = "Ana"


@app.get("/")
def index(request: Request):
    values = {"title": title, "film": film}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    values = {"author": author}
    return templates.TemplateResponse(request, "about.html", values)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
