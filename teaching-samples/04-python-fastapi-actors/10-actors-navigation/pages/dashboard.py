from fastapi import APIRouter, Request

from services import actor_service
from templating import templates

router = APIRouter()


@router.get("/dashboard")
def show(request: Request):
    actors = actor_service.get_actors()
    top_actors = actors[:3]  # the first three actors of the list

    return templates.TemplateResponse(request, "dashboard.html", {"actors": top_actors})
