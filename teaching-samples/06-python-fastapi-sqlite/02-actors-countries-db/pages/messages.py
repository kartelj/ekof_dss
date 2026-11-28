from fastapi import APIRouter, Request, status
from fastapi.responses import RedirectResponse

from services import messaging_service

router = APIRouter()


@router.post("/messages/clear")
def clear_messages(request: Request):
    messaging_service.clear()

    # back to the page on which the button was pressed (the browser sends its address)
    return RedirectResponse(request.headers.get("referer", "/"), status_code=status.HTTP_303_SEE_OTHER)
