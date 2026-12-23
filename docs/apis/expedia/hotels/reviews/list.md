# Expedia hotel reviews API

> A hotel's guest reviews on Expedia, 20 a page: the score in stars out of 5 (out of 10 in ext.score) with its label, title and text, when it was written, the guest's first name as Expedia shows it, the month and nights of the stay (ext.stayed, ext.nights), what they liked and disliked, whether the stay was verified, the language, photos and the hotel's reply. sort and since (a date) pick the order and how far back. Who the guest travelled with is never given.

Canonical page: https://okdata.online/apis/expedia/hotels/reviews/list/

- **Endpoint**: `GET /v1/expedia/list/hotel_reviews`
- **ID**: `expedia.list.hotel_reviews`
- **Price**: $0.0035 per call · about 20 reviews per page
- **Returns**: a page of about 20 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The hotel's Expedia page link, as in the url of expedia.search.hotels rows (Hotels.com hotel links work too). (e.g. `https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information`) |
| `sort` | string: newest / relevance / top_rated / most_helpful | no | `newest` | Order: newest (the default), relevance, top_rated or most_helpful. |
| `since` | string | no |  | Only reviews written on or after this date, YYYY-MM-DD. (e.g. `2026-06-01`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Review](https://okdata.online/docs/objects/review/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Review ID. |
| `product_id` | string | ID of the product reviewed. |
| `rating` | number \| null | Stars, 1 to 5. |
| `text` | string | Review text; empty when the buyer left only stars. |
| `translation` | string \| null | The review in English, as the store translates it; null where the store gives no translation. |
| `published_at` | string \| null | When it was posted, ISO 8601 in UTC (a day for platforms that show only the date). |
| `author_name` | string \| null | Reviewer name as the shop shows it, often masked. |
| `variant` | string \| null | The variant bought. |
| `images` | string[] \| null | Photos attached to the review. |
| `likes` | integer \| null | Likes on the review. |
| `verified_purchase` | boolean \| null | Whether the shop marks it as a verified purchase. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/expedia/list/hotel_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/expedia/list/hotel_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/expedia/list/hotel_reviews');
url.searchParams.set('url', "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rating, row.text.slice(0, 80));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "expedia.list.hotel_reviews",
    "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Expedia hotel reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6b0162c91239fb3f889895e3",
        "product_id": "969939",
        "rating": 5,
        "text": "There are truly phenomenal hotels in this world and the Park Hyatt and it’s staff are absolutely one of them.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-11-21T00:00:00Z",
        "author_name": "Robert",
        "variant": null,
        "images": null,
        "likes": null,
        "verified_purchase": true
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
    "capability": "expedia.list.hotel_reviews",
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

### How much does the Expedia hotel reviews API cost?

One call costs $0.0035 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [Expedia car rental search](https://okdata.online/apis/expedia/car_rentals/search/): $0.0035 per call · about 20 products per page
