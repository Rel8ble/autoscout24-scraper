"""Run the AutoScout24 Scraper & API on Apify and save the rows to autoscout24-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "searches": [
        "BMW X3",
        "Audi Q5"
    ],
    "countries": [
        "DE",
        "AT"
    ],
    "fuels": [
        "diesel"
    ],
    "yearFrom": 2019,
    "mileageTo": 100000,
    "sort": "price-asc",
    "maxItemsPerSearch": 500
}

run = client.actor("rel8ble/autoscout24-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("autoscout24-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("autoscout24-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("id"), row.get("title"), row.get("version"))
