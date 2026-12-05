"""The page / - the shopping list - and the functions of its two buttons."""

from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import RedirectResponse

from services import item_service
from templating import templates

router = APIRouter()

title = "Shopping list"


@router.get("/")
def show(request: Request, budget: int = 5000):
    items = item_service.get_items()
    total = item_service.total_price()
    return templates.TemplateResponse(
        request, "index.html", {"title": title, "items": items, "total": total, "budget": budget}
    )


@router.post("/items/add")
def add(name: Annotated[str, Form()], price: Annotated[int, Form()]):
    """Executed when the button Add is pressed."""
    item_service.add_item(name, price)
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/items/clear")
def clear():
    """Executed when the button Clear the list is pressed."""
    item_service.clear_items()
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
