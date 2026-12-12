"""
Step 07: a page for every item: /items/0, /items/1, /items/2 ... The number is the position
of the item in the list.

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

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{number}")
def item_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(items):
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = items[position]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
