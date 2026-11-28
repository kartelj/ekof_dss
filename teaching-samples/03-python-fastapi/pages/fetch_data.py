"""
Reading data: the weather forecasts are read from a file in the JSON format.
"""

import datetime
import json
from dataclasses import dataclass

from fastapi import APIRouter, Request

from templating import BASE_DIR, templates

router = APIRouter()


@dataclass
class WeatherForecast:
    """The forecast for one day."""

    date: datetime.date
    temperature_c: int
    temperature_f: int
    summary: str


@router.get("/fetch-data")
def show(request: Request):
    text = (BASE_DIR / "sample-data" / "weather.json").read_text(encoding="utf-8")

    # json.loads turns the text into Python lists and dictionaries
    forecasts = []
    for item in json.loads(text):
        forecast = WeatherForecast(
            date=datetime.date.fromisoformat(item["date"]),
            temperature_c=item["temperature_c"],
            temperature_f=32 + round(item["temperature_c"] * 9 / 5),  # from Celsius to Fahrenheit
            summary=item["summary"],
        )
        forecasts.append(forecast)

    return templates.TemplateResponse(request, "fetch_data.html", {"forecasts": forecasts})
