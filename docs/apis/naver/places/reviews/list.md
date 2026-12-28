# Naver place reviews API

> Visitors' reviews of a place on Naver Map (a restaurant, café, shop…), newest first, 50 a page: stars, text, whether the visit was proven with a receipt or payment record (verified_purchase), and in ext the place's name, when the review was written and when the visit was as Naver words it (posted_label, visited_label, such as 12.19.토), the reviewer's visit count there and how often the review was read. Reviewers are not named.

Canonical page: https://okdata.online/apis/naver/places/reviews/list/

- **Endpoint**: `GET /v1/naver/list/place_reviews`
- **ID**: `naver.list.place_reviews`
- **Price**: $0.0035 per call · about 50 reviews per page
- **Returns**: a page of about 50 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 50 reviews. Collecting 1,000 reviews takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The place ID: the number in its map.naver.com/p/entry/place/<id> link. Give id or url. (e.g. `2048090882`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://map.naver.com/p/entry/place/2048090882`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/naver/list/place_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=2048090882'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/naver/list/place_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "2048090882"},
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
const url = new URL('https://api.okdata.online/v1/naver/list/place_reviews');
url.searchParams.set('id', "2048090882");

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
    "capability": "naver.list.place_reviews",
    "id": "2048090882"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Naver place reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7667220239340095245",
        "product_id": "1732296652516463425",
        "rating": 5,
        "text": "Charges on the USB in my car. Excellent for coffee on the go.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-07-27T14:10:24Z",
        "author_name": "T** M**h",
        "variant": "Default",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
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
    "capability": "naver.list.place_reviews",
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

### How much does the Naver place reviews API cost?

One call costs $0.0035 and returns one page of about 50 reviews. Collecting 1,000 reviews takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Naver account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Naver; nothing is fetched with your own Naver account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Naver does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Naver endpoints

- [Naver blog search](https://okdata.online/apis/naver/posts/search/): $0.0035 per call · about 10 posts per page
- [Naver blog post details](https://okdata.online/apis/naver/posts/get/): $0.0035 per call
- [Naver blog post comments](https://okdata.online/apis/naver/posts/comments/list/): $0.06 per call · about 20 comments per page
- [A Naver blog's posts](https://okdata.online/apis/naver/blogs/posts/list/): $0.095 per call · about 20 posts per page
- [Naver News by section](https://okdata.online/apis/naver/news/section/list/): $0.022 per call · about 30 results per page
- [Naver News comments](https://okdata.online/apis/naver/news/comments/list/): $0.0025 per call · about 50 comments per page
- [Naver News most read](https://okdata.online/apis/naver/news/trending/): $0.045 per call · about 50 results per page
- [Naver Knowledge iN search](https://okdata.online/apis/naver/questions/search/): $0.009 per call · about 10 posts per page
- [Naver search suggestions](https://okdata.online/apis/naver/suggestions/list/): $0.0035 per call · about 10 board entries per page
