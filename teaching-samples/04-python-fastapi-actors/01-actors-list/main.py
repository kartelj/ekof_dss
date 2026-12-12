"""
Step 01: the list of the actors, in a table.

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


@app.get("/")
def index(request: Request):
    values = {"actors": actors}
    return templates.TemplateResponse(request, "index.html", values)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
