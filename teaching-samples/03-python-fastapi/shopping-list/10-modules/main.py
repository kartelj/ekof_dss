"""
Step 10: the application in modules.

The application does the same as in step 09, but its code is split into modules:

    main.py                      creates the application and adds the pages to it
    templating.py                the template engine, shared by all the pages
    pages/shopping_list.py       the page /, and the functions of its buttons
    pages/item_detail.py         the page of one item: /items/0, /items/1 ...
    pages/about.py               the page /about
    services/item_service.py     the list of the items, and the functions that work with it

Start it with      python main.py
and then open      http://localhost:8000
"""

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from pages import about, item_detail, shopping_list
from templating import BASE_DIR

app = FastAPI(title="Shopping list")

# the files of the folder static are sent to the browser unchanged (here: the style sheet)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# every page of the application is added here
app.include_router(shopping_list.router)
app.include_router(item_detail.router)
app.include_router(about.router)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
