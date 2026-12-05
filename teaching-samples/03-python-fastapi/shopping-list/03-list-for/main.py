"""
Step 03: the whole list.

The page / shows all the items of a list: the template repeats a piece of HTML
for every item ({% for %}). The total is calculated in Python, by a function.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI(title="Shopping list")  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the template engine

title = "Shopping list"
items = [  # a list of dictionaries, as in the shopping list of module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def total_price(items: list[dict]) -> int:
    """The sum of the prices of all the items."""
    total = 0
    for item in items:
        total = total + item["price"]
    return total


@app.get("/")
def index(request: Request):
    total = total_price(items)
    return templates.TemplateResponse(
        request, "index.html", {"title": title, "items": items, "total": total}
    )


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
