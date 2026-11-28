"""
The actors application with a database, step 1: the actors are in a table.

    browser  <-- HTML -->  web application  <-- SQL -->  database
                           (this program)                actors.db

This is the last step of the actors application (module 04), with one change: the
actor service keeps the actors in the SQLite database actors.db instead of a list in
memory (services/actor_service.py, database.py). The pages are almost the same.
Add an actor, restart the application - and the actor is still there.

Start it with      python main.py
and then open      http://localhost:8000
"""

import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from database import create_database
from pages import actor_detail, actors, dashboard, messages
from templating import BASE_DIR

create_database()  # the first time: makes the file actors.db, with the first actors

app = FastAPI(title="Vanity Fair")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(dashboard.router)
app.include_router(actors.router)
app.include_router(actor_detail.router)
app.include_router(messages.router)


@app.get("/")
def index():
    """The application starts with the dashboard."""
    return RedirectResponse("/dashboard")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
