"""New Facebook and Instagram ads from competitors, longest running first > competitor_meta_ads.csv.
Run it weekly; with a monitor name only ads not seen before come back.
Ads that run for weeks are usually the ones that work.

Cost: about $0.0005 per ad.
Usage: python competitor_meta_ads.py "Allbirds,On Running" US allbirds-weekly
       (advertisers, country code or ALL, optional monitor name for only-new runs)
"""

import csv
import sys

from _apify import run

brands = (sys.argv[1] if len(sys.argv) > 1 else "Allbirds").split(",")
country = sys.argv[2] if len(sys.argv) > 2 else "US"
monitor = sys.argv[3] if len(sys.argv) > 3 else None

payload = {
    "advertisers": [b.strip() for b in brands],
    "country": country,
    "activeStatus": "active",
    "maxAdsPerAdvertiser": 100,
    "maxItems": 500,
}
if monitor:
    payload |= {"onlyNew": True, "monitorName": monitor}
ads = run("tacps126~meta-ad-library-scraper", payload)
ads.sort(key=lambda a: a.get("daysRunning") or 0, reverse=True)

with open("competitor_meta_ads.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "advertiser",
            "days running",
            "first shown",
            "format",
            "headline",
            "call to action",
            "landing page",
            "text",
            "ad",
        ]
    )
    for a in ads:
        w.writerow(
            [
                a.get("advertiserName"),
                a.get("daysRunning"),
                a.get("firstShown"),
                a.get("format"),
                a.get("headline"),
                a.get("callToAction"),
                a.get("landingUrl"),
                (a.get("text") or "").replace("\n", " "),
                a.get("adUrl"),
            ]
        )
print(f"{len(ads)} ads > competitor_meta_ads.csv")
