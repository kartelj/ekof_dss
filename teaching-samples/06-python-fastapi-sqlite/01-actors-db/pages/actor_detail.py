import datetime
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse

from models.actor import Actor
from services import actor_service, messaging_service
from templating import templates

router = APIRouter()


def find_actor(actors: list[Actor], actor_id: int) -> Actor:
    """Returns the actor with the given id; if there is no such actor, the answer is 404 Not Found."""
    for actor in actors:
        if actor.id == actor_id:
            return actor
    raise HTTPException(status_code=404, detail="Actor not found")


@router.get("/actordetail/{actor_id}")
def show(request: Request, actor_id: int):
    """The parameter actor_id gets its value from the path of the address: /actordetail/3"""
    selected_actor = find_actor(actor_service.get_actors(), actor_id)

    messaging_service.add(f"Actor selected: {selected_actor.first_name} {selected_actor.last_name}")

    return templates.TemplateResponse(
        request, "actor_detail.html", {"selected_actor": selected_actor}
    )


@router.post("/actordetail/{actor_id}")
def save(
    actor_id: int,
    first_name: Annotated[str, Form()] = "",
    last_name: Annotated[str, Form()] = "",
    country_code: Annotated[str, Form()] = "",
    date_of_birth: Annotated[datetime.date | None, Form()] = None,
):
    actor = find_actor(actor_service.get_actors(), actor_id)

    actor.first_name = first_name
    actor.last_name = last_name
    actor.country_code = country_code
    actor.date_of_birth = date_of_birth
    # the new line, compared with module 04: the change is written into the database
    actor_service.update(actor)

    # navigate back to the page of this actor
    return RedirectResponse(f"/actordetail/{actor.id}", status_code=status.HTTP_303_SEE_OTHER)
