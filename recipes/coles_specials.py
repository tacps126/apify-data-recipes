"""Coles products on special for your searches, biggest saving first > coles_specials.csv.
Run it weekly; with a monitor name only new or re-priced products come back.

Cost: about $0.0015 per product.
Usage: python coles_specials.py "tim tam,coffee pods" weekly-specials
       (search words, optional monitor name for only-changed runs)
"""

import csv
import sys

from _apify import run

terms = (sys.argv[1] if len(sys.argv) > 1 else "tim tam,coffee pods").split(",")
monitor = sys.argv[2] if len(sys.argv) > 2 else None

payload = {
    "searchTerms": [t.strip() for t in terms],
    "onlySpecials": True,
    "maxItemsPerSource": 200,
    "maxItems": 1000,
}
if monitor:
    payload |= {"onlyChanges": True, "monitorName": monitor}
items = run("tacps126~coles-products", payload)
items.sort(key=lambda p: p.get("saveAmount") or 0, reverse=True)

with open("coles_specials.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["product", "brand", "size", "price", "was", "save", "offer", "unit price", "url"])
    for p in items:
        w.writerow(
            [
                p.get("name"),
                p.get("brand"),
                p.get("size"),
                p.get("price"),
                p.get("wasPrice"),
                p.get("saveAmount"),
                p.get("offerDescription") or p.get("saveStatement"),
                p.get("comparablePrice") or p.get("unitPrice"),
                p.get("url"),
            ]
        )
print(f"{len(items)} products on special > coles_specials.csv")
