"""
Exercise 4: a page with the number of items and the total of every category.

Make the database once, with      python create_database.py
Start the application with        python main.py
and then open                     http://localhost:8000
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import database

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    items = database.query("""
        SELECT item_id, name, price, category_name
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        ORDER BY item_id
    """)
    categories = database.query("SELECT * FROM category ORDER BY category_name")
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

    values = {"title": title, "items": items, "categories": categories, "total": total,
              "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{item_id}")
def item_detail(request: Request, item_id: str):
    rows = database.query("SELECT * FROM item WHERE item_id = ?", [item_id])
    if len(rows) == 0:
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = rows[0]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form(""), category_id: str = Form("")):
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    database.change(
        "INSERT INTO item (name, price, category_id) VALUES (?, ?, ?)",
        [name, number, category_id],
    )
    return RedirectResponse("/", status_code=303)


@app.post("/items/clear")
def clear_items():
    database.change("DELETE FROM item")
    return RedirectResponse("/", status_code=303)


@app.get("/categories")
def categories(request: Request):
    rows = database.query("""
        SELECT category_name, COUNT(*) AS number, SUM(price) AS total
        FROM item
        INNER JOIN category ON category.category_id = item.category_id
        GROUP BY category_name
    """)
    values = {"categories": rows}
    return templates.TemplateResponse(request, "categories.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
