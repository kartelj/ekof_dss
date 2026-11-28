"""
The actors application with a database, step 2: actors and countries.

    browser  <-- HTML -->  web application  <-- SQL -->  database
                           (this program)                actors.db

The database has two tables: country, and actor, which refers to its country by the
foreign key country_id. The pages show and change both. The rules of the database
are checked by the DBMS itself: try to delete a country that still has actors, and
look at the messages.

Start it with      python main.py
and then open      http://localhost:8000
"""

import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from database import create_database
from pages import actor_detail, actors, countries, country_detail, dashboard, messages
from templating import BASE_DIR

create_database()  # the first time: makes the file actors.db, with the first countries and actors

app = FastAPI(title="Vanity Fair")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(dashboard.router)
app.include_router(actors.router)
app.include_router(actor_detail.router)
app.include_router(countries.router)
app.include_router(country_detail.router)
app.include_router(messages.router)


@app.get("/")
def index():
    """The application starts with the dashboard."""
    return RedirectResponse("/dashboard")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
