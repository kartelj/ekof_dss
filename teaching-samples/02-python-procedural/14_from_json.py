"""
From JSON to objects: the weather forecasts of a file become objects of a data class.

    python 14_from_json.py
"""

import datetime
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class WeatherForecast:
    date: datetime.date
    temperature_c: int
    summary: str


# the file sample-data/weather.json, in the folder of this program
text = (Path(__file__).parent / "sample-data" / "weather.json").read_text(encoding="utf-8")

forecasts = []
for item in json.loads(text):              # item is a dictionary
    forecast = WeatherForecast(
        date=datetime.date.fromisoformat(item["date"]),    # the text "2026-10-05" becomes a date
        temperature_c=item["temperature_c"],
        summary=item["summary"],
    )
    forecasts.append(forecast)

print(forecasts[0])
for f in forecasts:
    print(f"{f.date.strftime('%d.%m.%Y')}  {f.temperature_c:3} C  {f.summary}")
