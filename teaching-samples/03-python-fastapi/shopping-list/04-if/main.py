"""
Step 04: a decision in the template: an item of 1000 RSD or more is expensive.
Only templates/index.html has changed.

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

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


@app.get("/")
def index(request: Request):
    total = 0
    for item in items:
        total = total + item["price"]
    values = {"title": title, "items": items, "total": total}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
