from fastapi import APIRouter, Request

from services import actor_service
from templating import templates

router = APIRouter()


@router.get("/actors")
def show(request: Request):
    actors = actor_service.get_actors()

    return templates.TemplateResponse(request, "actors.html", {"actors": actors})
