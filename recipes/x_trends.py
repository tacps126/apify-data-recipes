"""What is trending on X (Twitter) now in several places, side by side > x_trends.csv.
Run it hourly or daily; with a monitor name only trends not seen before come back.

Cost: about $0.0002 per trend.
Usage: python x_trends.py "worldwide,US,India,London" uk-news
       (places: worldwide, country codes or names, cities; optional monitor name)
"""

import csv
import sys

from _apify import run

places = (sys.argv[1] if len(sys.argv) > 1 else "worldwide,US").split(",")
monitor = sys.argv[2] if len(sys.argv) > 2 else None

payload = {"xTrendsPlaces": [p.strip() for p in places], "maxTrendsPerGeo": 30}
if monitor:
    payload |= {"onlyNew": True, "monitorName": monitor}
trends = run("tacps126~x-trends-scraper", payload)
trends.sort(key=lambda t: (t.get("place") or "", t.get("rank") or 99))

with open("x_trends.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["place", "rank", "trend", "posts", "as of", "search"])
    for t in trends:
        w.writerow(
            [
                t.get("place"),
                t.get("rank"),
                t.get("term"),
                t.get("postVolume"),
                t.get("asOf"),
                t.get("url"),
            ]
        )
print(f"{len(trends)} trends > x_trends.csv")
