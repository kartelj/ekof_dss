"""The page of one item: /items/0, /items/1 ..."""

from fastapi import APIRouter, HTTPException, Request

from services import item_service
from templating import templates

router = APIRouter()


@router.get("/items/{number}")
def show(request: Request, number: int):
    item = item_service.get_item(number)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    price_with_vat = round(item["price"] * 1.2, 2)
    return templates.TemplateResponse(
        request, "item_detail.html", {"item": item, "price_with_vat": price_with_vat}
    )
