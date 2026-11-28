"""
Tuples and dictionaries; the data of a JSON file become a list of dictionaries.

    python 12_tuples_dictionaries.py
"""

import json
from pathlib import Path

product = ("notebook", 1250.0)             # a tuple: values in parentheses, with commas
print(product[0])                          # notebook
name, price = product                      # unpacking: one name for every element
print(name, price)                         # notebook 1250.0


def min_max(arr):
    return min(arr), max(arr)              # two results, given back as one tuple


lowest, highest = min_max([24, 48, 96])
print(lowest, highest)                     # 24 96

forecast = {"date": "2026-10-05", "temperature_c": 1, "summary": "Freezing"}
print(forecast["summary"])                 # Freezing     a value is found by its key
forecast["temperature_c"] = 3              # the value of an existing key is replaced
forecast["wind"] = "strong"                # a new key is added
print(len(forecast), "rain" in forecast)   # 4 False
for key, value in forecast.items():
    print(key, "=", value)

# the file sample-data/weather.json, in the folder of this program
text = (Path(__file__).parent / "sample-data" / "weather.json").read_text(encoding="utf-8")
forecasts = json.loads(text)               # the JSON text becomes a list of dictionaries
print(len(forecasts), "forecasts")
for f in forecasts:
    print(f["date"], f["temperature_c"], f["summary"])
