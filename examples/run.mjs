// Run the AutoScout24 Scraper & API on Apify from Node.js.
// npm install apify-client   then   APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN ?? '<YOUR_APIFY_TOKEN>' });

const input = {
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
};

const run = await client.actor('rel8ble/autoscout24-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
writeFileSync('autoscout24-scraper.json', JSON.stringify(items, null, 2));
for (const row of items.slice(0, 5)) console.log(row.id, row.title, row.version);
