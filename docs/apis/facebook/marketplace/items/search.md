# Facebook Marketplace search API

> Marketplace listings matching keywords in a city: title, price, currency, picture, where it is (ext.location) and when it was listed (ext.posted_at). The seller is never returned.

Canonical page: https://okdata.online/apis/facebook/marketplace/items/search/

- **Endpoint**: `GET /v1/facebook/search/marketplace_items`
- **ID**: `facebook.search.marketplace_items`
- **Price**: $0.0035 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.0035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `bicycle`) |
| `location` | string | no |  | Marketplace's code for the city, as in facebook.com/marketplace/<code>/ (nyc, la, london, sydney…). New York when left out. (e.g. `nyc`) |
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
curl -G "https://api.okdata.online/v1/facebook/search/marketplace_items" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=bicycle'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/search/marketplace_items",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "bicycle"},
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
const url = new URL('https://api.okdata.online/v1/facebook/search/marketplace_items');
url.searchParams.set('query', "bicycle");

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
    "capability": "facebook.search.marketplace_items",
    "query": "bicycle"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Facebook Marketplace search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1732296652516463425",
        "url": "https://www.tiktok.com/shop/pdp/1732296652516463425",
        "title": "Fanttik Cafein 11 Portable Espresso Machine",
        "price": 181.99,
        "original_price": 207.99,
        "currency": "USD",
        "sold": 2092,
        "rating": 4.7,
        "reviews": 214,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "7495128284160625473",
          "name": "Fanttik",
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
    "capability": "facebook.search.marketplace_items",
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

### How much does the Facebook Marketplace search API cost?

One call costs $0.0035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Facebook account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Facebook; nothing is fetched with your own Facebook account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Facebook does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Facebook endpoints

- [Facebook post search](https://okdata.online/apis/facebook/posts/search/): $0.075 per call · about 10 posts per page
- [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/): $0.075 per call
- [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/): $0.075 per call · about 3 posts per page
- [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/): $0.075 per call · about 10 comments per page
- [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/): $0.005 per call
- [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/): $0.005 per call · about 5 posts per page
- [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/): $0.005 per call · about 10 posts per page
- [Facebook post detail](https://okdata.online/apis/facebook/posts/get/): $0.005 per call
- [Facebook Page search](https://okdata.online/apis/facebook/pages/search/): $0.0035 per call · about 10 accounts per page
- [Facebook Marketplace listing](https://okdata.online/apis/facebook/marketplace/items/get/): $0.0025 per call
- [Facebook event](https://okdata.online/apis/facebook/events/get/): $0.0025 per call
- [Facebook event search](https://okdata.online/apis/facebook/events/search/): $0.0025 per call · about 10 results per page
- [Facebook Page events](https://okdata.online/apis/facebook/pages/events/list/): $0.0025 per call · about 8 results per page
- [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Facebook Answers page](https://okdata.online/apis/facebook/answers/get/): $0.005 per call
- [Facebook page videos](https://okdata.online/apis/facebook/pages/videos/list/): $0.005 per call · about 10 videos per page
