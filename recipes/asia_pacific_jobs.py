"""Jobs across Asia-Pacific job boards in one run > asia_pacific_jobs.csv, newest first.

Cost: about $0.0008 per job plus a small start fee.
Usage: python asia_pacific_jobs.py "data engineer" "sg,my,au"
"""

import csv
import sys

from _apify import run

query = sys.argv[1] if len(sys.argv) > 1 else "data engineer"
countries = (sys.argv[2] if len(sys.argv) > 2 else "sg,my").split(",")

jobs = run(
    "tacps126~asia-pacific-jobs-scraper",
    {
        "query": query,
        "countries": [c.strip().lower() for c in countries if c.strip()],
        "maxItems": 100,
    },
    timeout=600,
)
jobs.sort(key=lambda j: j.get("postedAtIso") or "", reverse=True)

with open("asia_pacific_jobs.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["posted", "title", "company", "country", "city", "salary", "source", "url"])
    for j in jobs:
        w.writerow(
            [
                (j.get("postedAtIso") or "")[:10],
                j.get("title"),
                j.get("company"),
                j.get("countryCode"),
                j.get("city"),
                j.get("salaryText"),
                j.get("source"),
                j.get("url"),
            ]
        )
print(f"{len(jobs)} jobs > asia_pacific_jobs.csv")
