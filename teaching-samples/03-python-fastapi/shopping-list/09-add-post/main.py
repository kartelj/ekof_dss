"""
Step 09: a POST form - changing the list.

The page / has a form for a new item, with two buttons. Add sends the form to /items/add,
Clear the list to /items/clear - both with the method POST: the values travel in the body
of the request. Each function changes the list, and then sends the browser back to the page
(Post/Redirect/Get).

The list lives in a variable of this module: it is shared by everybody who uses the application,
and it is back at its three items when the program restarts.

Start it with      python main.py
and then open      http://localhost:8000
"""

from pathlib import Path
from typing import Annotated

import uvicorn
from fastapi import FastAPI, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse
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


@app.post("/items/add")
def add_item(name: Annotated[str, Form()], price: Annotated[int, Form()]):
    """Executed when the button Add is pressed: the new item is appended to the list."""
    items.append({"name": name, "price": price})
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@app.post("/items/clear")
def clear_items():
    """Executed when the button Clear the list is pressed."""
    global items  # the function gives the variable of the module a new value
    items = []
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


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
