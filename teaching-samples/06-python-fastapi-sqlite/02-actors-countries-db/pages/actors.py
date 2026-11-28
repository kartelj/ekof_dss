from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import RedirectResponse

from services import actor_service, country_service, messaging_service
from templating import templates

router = APIRouter()


@router.get("/actors")
def show(request: Request):
    countries = country_service.get_countries()  # for the list in the form for a new actor
    actors = actor_service.get_actors()

    return templates.TemplateResponse(request, "actors.html", {"actors": actors, "countries": countries})


@router.post("/actors")
def add(
    country_id: Annotated[int, Form()],
    first_name: Annotated[str, Form()] = "",
    last_name: Annotated[str, Form()] = "",
):
    # the service returns False if the database refuses the change; it reports the reason in the messages
    if actor_service.add(first_name, last_name, country_id):
        messaging_service.add(f"Actor added: {first_name} {last_name}")

    return RedirectResponse("/actors", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/actors/{actor_id}/delete")
def delete(actor_id: int):
    """
    An HTML form can send only GET and POST requests,
    so the request for deleting is a POST to an address that ends with /delete.
    """
    for actor in actor_service.get_actors():
        if actor.id == actor_id:
            if actor_service.delete(actor):
                messaging_service.add(f"Actor deleted: {actor.first_name} {actor.last_name}")
            break

    return RedirectResponse("/actors", status_code=status.HTTP_303_SEE_OTHER)
