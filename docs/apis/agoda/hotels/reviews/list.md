# Agoda hotel reviews API

> A hotel's guest reviews on Agoda, 20 a page, newest first (the default), by highest or lowest score, or most helpful first: the score in stars out of 5 (out of 10 in ext.score), title and text, photos, when it was written, the room booked (variant), the check-in date (ext.stayed), the kind of trip (ext.traveler_type, such as Couple or Business traveler), the hotel's reply (ext.response) and how many reviews the hotel has (ext.total_reviews). Reviews Agoda shows from Booking.com are left out. Reviewers are not named.

Canonical page: https://okdata.online/apis/agoda/hotels/reviews/list/

- **Endpoint**: `GET /v1/agoda/list/hotel_reviews`
- **ID**: `agoda.list.hotel_reviews`
- **Price**: $0.0025 per call · about 20 reviews per page
- **Returns**: a page of about 20 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Competitor monitoring

## Price

One call costs $0.0025 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The hotel's Agoda ID, as in the id of agoda.search.hotels rows, or an agoda.com link with hid=<ID> in it. (e.g. `926801`) |
| `sort` | string: newest / highest / lowest / helpful | no | `newest` | Order: newest (the default), highest or lowest score first, or most helpful. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/agoda/list/hotel_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=926801'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/agoda/list/hotel_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "926801"},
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
const url = new URL('https://api.okdata.online/v1/agoda/list/hotel_reviews');
url.searchParams.set('id', "926801");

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
    "capability": "agoda.list.hotel_reviews",
    "id": "926801"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Agoda hotel reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1215265055",
        "product_id": "926801",
        "rating": 3.6,
        "text": "A Nice Place to Stay\n\nNice area after a long day. Can walk to Ueno station too. Near to Inaricho station. Has some groceries stores quite nearby. Only no individual aircond in the room; centralized.",
        "translation": null,
        "published_at": "2026-12-17T04:27:10.000Z",
        "author_name": null,
        "variant": "Standard Queen Non-Smoking",
        "images": null,
        "likes": null,
        "verified_purchase": null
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
    "capability": "agoda.list.hotel_reviews",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Agoda hotel reviews API cost?

One call costs $0.0025 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Agoda account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Agoda; nothing is fetched with your own Agoda account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Agoda does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Agoda endpoints

- [Agoda city search](https://okdata.online/apis/agoda/cities/search/): $0.0025 per call · about 20 results per page
- [Agoda hotel search](https://okdata.online/apis/agoda/hotels/search/): $0.0025 per call · about 20 results per page
