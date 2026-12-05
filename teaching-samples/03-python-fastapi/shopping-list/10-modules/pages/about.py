"""The page /about."""

from fastapi import APIRouter, Request

from templating import templates

router = APIRouter()


@router.get("/about")
def show(request: Request):
    return templates.TemplateResponse(request, "about.html")
