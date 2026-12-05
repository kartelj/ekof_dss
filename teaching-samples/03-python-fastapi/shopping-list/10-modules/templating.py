"""The template engine, shared by all the pages of the application."""

from pathlib import Path

from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

templates = Jinja2Templates(directory=BASE_DIR / "templates")
