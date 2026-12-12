"""
Step 02: values. The function index sends a text and a dictionary to its template.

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
item = {"name": "notebook", "price": 1250}  # a dictionary, as in module 02


@app.get("/")
def index(request: Request):
    values = {"title": title, "item": item}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
