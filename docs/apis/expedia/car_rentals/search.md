# Expedia car rental search API

> Rental cars on Expedia for a pick-up place and dates, about 20 a page: the car (title, such as Toyota Camry or similar, and its class), the price a day and the total for the dates, the rental company (shop.name), its rating in stars out of 5 where shown (out of 10 in ext.score), features (seats, doors, air conditioning…), pick-up and drop-off place, date and time, and a photo. Without dates: a two-day rental 30 days from today.

Canonical page: https://okdata.online/apis/expedia/car_rentals/search/

- **Endpoint**: `GET /v1/expedia/search/car_rentals`
- **ID**: `expedia.search.car_rentals`
- **Price**: $0.0035 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | The pick-up place, as on Expedia (a city or an airport), or a full Expedia car search link. (e.g. `Las Vegas, Nevada, United States of America`) |
| `start_date` | string | no |  | Pick-up date, YYYY-MM-DD. (e.g. `2027-01-21`) |
| `end_date` | string | no |  | Drop-off date, YYYY-MM-DD; the pick-up day when left out. (e.g. `2027-01-23`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Product](https://okdata.online/docs/objects/product/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Product ID in the shop. |
| `url` | string | Product page. |
| `title` | string | Product title. |
| `price` | number \| null | Current price (the lowest variant), in the currency given. |
| `original_price` | number \| null | List price before discount, where shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `sold` | integer \| null | Units sold, as the shop shows it. |
| `rating` | number \| null | Average stars, 0 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `images` | string[] \| null | Product image URLs. |
| `shop` | ShopRef | Who sells it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/expedia/search/car_rentals" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Las Vegas, Nevada, United States of America'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/expedia/search/car_rentals",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Las Vegas, Nevada, United States of America"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/expedia/search/car_rentals');
url.searchParams.set('query', "Las Vegas, Nevada, United States of America");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "expedia.search.car_rentals",
    "query": "Las Vegas, Nevada, United States of America"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Expedia car rental search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "cb7e5975-954b-4f39-a704-67461ffca702",
        "url": "https://www.expedia.com/carsearch/details",
        "title": "Toyota Camry or similar",
        "price": 35.99,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "Payless",
          "name": "Payless",
          "url": null
        }
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "expedia.search.car_rentals",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Expedia car rental search API cost?

One call costs $0.0035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Expedia account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Expedia; nothing is fetched with your own Expedia account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Expedia does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Expedia endpoints

- [Expedia hotel search](https://okdata.online/apis/expedia/hotels/search/): $0.0035 per call · about 24 results per page
- [Expedia hotel details](https://okdata.online/apis/expedia/hotels/get/): $0.0035 per call
- [Expedia hotel reviews](https://okdata.online/apis/expedia/hotels/reviews/list/): $0.0035 per call · about 20 reviews per page
