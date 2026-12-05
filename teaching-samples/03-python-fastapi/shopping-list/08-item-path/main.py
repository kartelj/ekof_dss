"""
Step 08: a value in the path - a page for every item.

Every item of the list is a link to its own page: /items/0, /items/1, /items/2 ...
The number in the path is the position of the item in the list, counted from 0.
For a number that is not in the list, the answer is 404 Not Found.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI(title="Shopping list")  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the template engine

# the files of the folder static are sent to the browser unchanged (here: the style sheet)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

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
def index(request: Request, budget: int = 5000):
    total = total_price(items)
    return templates.TemplateResponse(
        request, "index.html", {"title": title, "items": items, "total": total, "budget": budget}
    )


@app.get("/items/{number}")
def item_detail(request: Request, number: int):
    if number < 0 or number >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")
    item = items[number]
    price_with_vat = round(item["price"] * 1.2, 2)
    return templates.TemplateResponse(
        request, "item_detail.html", {"item": item, "price_with_vat": price_with_vat}
    )


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
