"""MercadoLibre prices for a search in one country, cheapest first > mercadolibre_prices.csv.
Run it daily; with a monitor name only new products and price changes come back,
with the old price next to the new one.

Cost: about $0.0025 per product.
Usage: python mercadolibre_prices.py "iphone 15" BR iphone-br
       (search words, country code: AR BR MX CL CO PE UY..., optional monitor name)
"""

import csv
import sys

from _apify import run

query = sys.argv[1] if len(sys.argv) > 1 else "iphone 15"
country = sys.argv[2] if len(sys.argv) > 2 else "AR"
monitor = sys.argv[3] if len(sys.argv) > 3 else None

payload = {"searchTerms": [query], "country": country, "maxItemsPerSource": 200}
if monitor:
    payload |= {"onlyChanges": True, "monitorName": monitor}
items = run("tacps126~mercadolibre-scraper", payload)
items.sort(key=lambda p: p.get("price") or 0)

with open("mercadolibre_prices.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "product",
            "price",
            "currency",
            "was",
            "discount %",
            "free shipping",
            "seller",
            "sold",
            "change",
            "url",
        ]
    )
    for p in items:
        w.writerow(
            [
                p.get("title"),
                p.get("price"),
                p.get("currency"),
                p.get("originalPrice"),
                p.get("discountPercent"),
                p.get("freeShipping"),
                p.get("seller"),
                p.get("soldQuantity"),
                p.get("changeType"),
                p.get("url"),
            ]
        )
print(f"{len(items)} products > mercadolibre_prices.csv")
