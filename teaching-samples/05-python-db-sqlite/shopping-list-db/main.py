"""
The shopping list of the lecture on FastAPI (step 09), with its items in a database.

The items and their categories are kept in the SQLite file shopping.db, in the tables
item and category. Instead of changing a list in memory, the functions send SQL to the
database, with the two functions of database.py: query() reads, change() changes.
Nothing is lost when the program restarts.

The first start makes the file shopping.db from the scripts of the folder database.
To start again with the first data, stop the application and delete shopping.db.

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

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI(title="Shopping list")  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the template engine

# the files of the folder static are sent to the browser unchanged (here: the style sheet)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

database.create_database()  # at the first start: makes shopping.db

title = "Shopping list"


def total_price(items: list[dict]) -> int:
    """The sum of the prices of all the items."""
    total = 0
    for item in items:
        total = total + item["price"]
    return total


@app.get("/")
def index(request: Request, budget: int = 5000):
    items = database.query(
        """
        SELECT item.item_id, item.name, item.price, category.name AS category
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        ORDER BY item.item_id
        """
    )
    categories = database.query("SELECT category_id, name FROM category ORDER BY name")
    total = total_price(items)
    return templates.TemplateResponse(
        request,
        "index.html",
        {"title": title, "items": items, "categories": categories, "total": total, "budget": budget},
    )


@app.post("/items/add")
def add_item(
    name: Annotated[str, Form()],
    price: Annotated[int, Form()],
    category_id: Annotated[int, Form()],
):
    """Executed when the button Add is pressed: the new item becomes a new row of the table item."""
    database.change(
        "INSERT INTO item (name, price, category_id) VALUES (?, ?, ?)",
        (name, price, category_id),
    )
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@app.post("/items/clear")
def clear_items():
    """Executed when the button Clear the list is pressed: all the rows of the table item are deleted."""
    database.change("DELETE FROM item")
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: int):
    """The page of one item. item_id is its primary key: /items/1, /items/2 ..."""
    rows = database.query(
        """
        SELECT item.name, item.price, category.name AS category
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        WHERE item.item_id = ?
        """,
        (item_id,),
    )
    if len(rows) == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    item = rows[0]
    price_with_vat = round(item["price"] * 1.2, 2)
    return templates.TemplateResponse(
        request, "item_detail.html", {"item": item, "price_with_vat": price_with_vat}
    )


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
