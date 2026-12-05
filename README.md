# AutoScout24 Scraper & API - Car Listings, Prices & Dealers

**AutoScout24 Scraper** is an unofficial AutoScout24 API and car listings scraper for AutoScout24, which calls itself Europe's largest online car marketplace (autoscout24.de, .at, .be, .es, .fr, .it, .lu, .nl and the English autoscout24.com). Give it a make and model, filters (price, first registration, mileage, fuel, gearbox, body type, power, dealer / private, new / used) or paste AutoScout24 search URLs, and get every matching vehicle as clean JSON, CSV or Excel: title, make, model, version, first registration, mileage, fuel, gearbox, power in kW and hp, price in EUR with **AutoScout24's own price rating** (super / good / fair / increased / high price), location, seller (dealer name, rating, phone), images and URL. Optionally the full offer page: equipment list, colour, body, doors, seats, emission class, previous owners, description, market median price, coordinates.

It reads the same server-rendered pages the website shows, over plain HTTP: no browser, no login, 20 listings per request, from datacenter IPs. AutoScout24 shows at most 4,000 listings for any one search; this scraper **splits big searches automatically** by price band, registration year and mileage and merges the results without duplicates, so "every used Volkswagen Golf in Germany" comes back complete.

Use it for **price monitoring and valuation** (what comparable cars list for, by country), **dealer lead generation** (dealers with stock of a given model, their phone numbers and ratings), **market research** (supply by model, fuel type and age across eight markets), **sourcing** (cheapest BMW X3 diesel under 100,000 km in Germany or Austria) and **arbitrage** between countries.

> **Store page:** [AutoScout24 Scraper & API - Car Listings, Prices & Dealers](https://apify.com/rel8ble/autoscout24-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## What it extracts

One dataset item per listing:

- **Vehicle**: `id`, `title`, `version`, `subtitle`, `make`, `model`, `modelGroup`, `variant`, `engine`, `vehicleType`, `offerType` (new / used / pre-registered / demonstration / employee-car / classic), `isNew`, `firstRegistration` (YYYY-MM), `mileageKm`, `fuel`, `fuelCode`, `transmission`, `powerKw`, `powerHp`, `engineDisplacementCcm`, `isDamaged`.
- **Price**: `price` (EUR), `priceText`, `priceRating` (AutoScout24's comparison with the market: super price, good price, fair price, increased price, high price), `isVatDeductible`, `previousPrice`, `isSuperDeal`, `availableNow`.
- **Where**: `country`, `zip`, `city`, `street`.
- **Seller**: `sellerType` (Dealer / Private), `sellerName`, `sellerId`, `sellerContactName`, `sellerPhones`, `sellerRating`, `sellerRatingsCount`, `sellerPage`, `sellerLogo` (dealers only; private sellers get no name, phone or contact).
- **Listing**: `isSponsored`, `adTier`, `leadsRange` (AutoScout24's interest indicator), `images`, `imageCount`, `url`, `sourceSearch`, `page`, `position`, `scrapedAt`.

With **Include offer details** on, each row also gets `description`, `bodyType`, `doors`, `seats`, `bodyColor`, `bodyColorOriginal`, `paintType`, `upholstery`, `upholsteryColor`, `cylinders`, `gears`, `driveTrain`, `fuelConsumption`, `co2Emission`, `emissionClass`, `electricRangeKm`, `previousOwners`, `hadAccident`, `isNonSmoker`, `hasFullServiceHistory`, `inspectionNew`, `warranty`, `originalMarket`, `equipment` (list), `priceNegotiable`, `priceNet`, `vatRate`, `dealerPrice`, `marketMedianPrice`, `sellerWebsite`, `sellerStockPage`, `latitude`, `longitude`, `listedAt`, `offerReference`, `carfaxReportUrl`, `detailImages`.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| title | make | model | mileageKm | price | country |
|---|---|---|---|---|---|
| BMW 320 | BMW | 320 | 336100 | 799 | DE |
| BMW 120 | BMW | 120 | 388450 | 1999 | DE |
| Jaguar XE | Jaguar | XE | 152000 | 6890 | DE |
| BMW 530 | BMW | 530 | 275411 | 1799 | DE |
| Opel Cascada | Opel | Cascada | 100000 | 6499 | DE |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install apify-client
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/autoscout24-scraper").call(run_input={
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
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/autoscout24-scraper').call({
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
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~autoscout24-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searches":["BMW X3","Audi Q5"],"countries":["DE","AT"],"fuels":["diesel"],"yearFrom":2019,"mileageTo":100000,"sort":"price-asc","maxItemsPerSearch":500}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/autoscout24-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/autoscout24-scraper).

## Pricing

Pay per result: **$0.25 per 1,000 listings** (raised from $0.19 on 1 Dec 2026; one result = one vehicle listing saved to the dataset; details included at the same price). No start fee and no charge per search.

## Use cases

- **Pricing and valuation**: median asking price of a 2019 Audi A4 Avant diesel automatic with under 100,000 km in Germany vs Italy; `priceRating` tells you how the site itself rates each car against the market.
- **Dealer leads**: every dealer in Austria with a Tesla in stock, with phone number, rating and stock page; `leadsRange` shows which listings get attention.
- **Sourcing for export or resale**: cheapest-first lists across several countries with mileage and first-registration filters; `onlineSinceDays: 1` on a daily schedule catches new listings the day they appear.
- **Market research**: supply counts per model, fuel and body type in eight markets (`siteTotal` per search is in the run summary).
- **AI agents**: "find hybrid SUVs under 25,000 EUR registered after 2020 in the Netherlands" maps straight onto the input fields.

## FAQ

### Is this an official AutoScout24 API?

No. It is an independent, unofficial tool, not affiliated with AutoScout24. It reads the public listing pages any visitor sees.

### Does it need a browser or an account?

No. It reads the server-rendered pages over HTTP.

### Why are private sellers without phone numbers?

Names, contacts and phones are collected for dealers only, by design.

### How do I get only new listings every day?

Schedule it with `onlineSinceDays: 1` and deduplicate on `id`.

### Which countries?

Germany, Austria, Belgium, Spain, France, Italy, Luxembourg and the Netherlands.

### How fast is it?

20 listings come from one request. The cloud demo (Volkswagen Golf, 20 listings) finished in about 5 seconds; 1,000 listings took 230 seconds in a cloud test through the datacenter proxy (21 Oct 2026).

## Limits

- **4,000 listings per single search** is AutoScout24's own limit (200 pages of 20). Deep search works around it by splitting into price bands, then registration years, then mileage bands, and the run summary lists the slices; a slice that is still above 4,000 after every split is read to its 4,000 and counted.
- **Make and model names must match AutoScout24's**. If a make or model is not recognised the run warns in the log and in the summary and returns the whole make (or, for an unknown make, the page is reported as not found). Pasting the browser URL into `startUrls` always works.
- **Sponsored listings** can repeat across pages; duplicates are removed by listing `id` and not charged.
- **Phone numbers and names are collected for dealers only.** Private sellers are returned without name, contact or phone.
- **Prices are in EUR** on all eight markets. Private-seller prices on some sites are shown without VAT details; `isVatDeductible` tells you whether VAT is itemised.
- **Details cost time, not money**: each offer page is about 0.5 MB and one request. A local test opened 8 offer pages in 4.5 seconds; large details runs have not been timed, so allow several minutes per 1,000 listings.
- Site counts (`siteTotal`) are AutoScout24's estimates and can differ from the number of unique listings by a few percent.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
