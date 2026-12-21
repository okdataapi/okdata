# Pinterest shopping search API

> Search Pinterest's shopping pins by keyword, up to 15 a page: each product's name, picture and description, the shop's website and the link to the product page, how often it was saved and when it was pinned. Price, rating and stock come only where Pinterest shows them, which is rare. The number on a page varies.

Canonical page: https://okdata.online/apis/pinterest/products/search/

- **Endpoint**: `GET /v1/pinterest/search/products`
- **ID**: `pinterest.search.products`
- **Price**: $0.06 per call · about 15 products per page
- **Returns**: a page of about 15 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 15 products. Collecting 1,000 products takes about 67 calls, $4.02 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `living room`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/pinterest/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=living room'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinterest/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "living room"},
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
const url = new URL('https://api.okdata.online/v1/pinterest/search/products');
url.searchParams.set('query', "living room");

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
    "capability": "pinterest.search.products",
    "query": "living room"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinterest shopping search and show the price range and the five best sellers, with links.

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
    "capability": "pinterest.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Pinterest shopping search API cost?

One call costs $0.06 and returns one page of about 15 products. Collecting 1,000 products takes about 67 calls, $4.02 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Pinterest account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Pinterest; nothing is fetched with your own Pinterest account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Pinterest does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Pinterest endpoints

- [Pinterest pin search](https://okdata.online/apis/pinterest/pins/search/): $0.005 per call · about 20 posts per page
- [Pinterest pin detail](https://okdata.online/apis/pinterest/pins/get/): $0.005 per call
- [Pinterest board pins](https://okdata.online/apis/pinterest/boards/pins/list/): $0.005 per call · about 16 posts per page
- [Pinterest account pins](https://okdata.online/apis/pinterest/users/pins/list/): $0.005 per call · about 15 posts per page
- [Pinterest account Idea Pins](https://okdata.online/apis/pinterest/users/idea_pins/list/): $0.06 per call · about 15 posts per page
- [Pinterest search within an account](https://okdata.online/apis/pinterest/users/pins/search/): $0.06 per call · about 25 posts per page
- [Pinterest related pins](https://okdata.online/apis/pinterest/pins/related/): $0.005 per call · about 12 posts per page
- [Pinterest board ideas](https://okdata.online/apis/pinterest/boards/pins/related/): $0.045 per call · about 25 posts per page
- [Pinterest search by image](https://okdata.online/apis/pinterest/pins/search_by_image/): $0.06 per call · about 25 posts per page
- [Pinterest pin search guides](https://okdata.online/apis/pinterest/pins/keywords/list/): $0.06 per call · about 20 results per page
- [Pinterest trending keywords](https://okdata.online/apis/pinterest/keywords/trending/): $0.095 per call · about 50 board entries per page
- [Pinterest product categories](https://okdata.online/apis/pinterest/product_categories/list/): $0.0025 per call · about 400 results per page
- [Pinterest product category trend](https://okdata.online/apis/pinterest/product_categories/history/): $0.007 per call
- [Pinterest Today](https://okdata.online/apis/pinterest/today/articles/list/): $0.06 per call · about 10 articles per page
- [Pinterest featured boards](https://okdata.online/apis/pinterest/boards/featured/list/): $0.06 per call · about 10 results per page
- [Pinterest merchant status](https://okdata.online/apis/pinterest/merchants/get/): $0.012 per call
- [Pinterest interest search](https://okdata.online/apis/pinterest/interests/search/): $0.06 per call · about 25 results per page
- [Pinterest board](https://okdata.online/apis/pinterest/boards/get/): $0.0035 per call
- [Pinterest board search](https://okdata.online/apis/pinterest/boards/search/): $0.06 per call · about 50 results per page
- [Pinterest account's boards](https://okdata.online/apis/pinterest/users/boards/list/): $0.0035 per call · about 20 results per page
- [Newest pins on a Pinterest board](https://okdata.online/apis/pinterest/boards/pins/newest/list/): $0.0035 per call · about 50 posts per page
- [Pinterest board sections](https://okdata.online/apis/pinterest/boards/sections/list/): $0.095 per call · about 25 results per page
- [Pins in a board section](https://okdata.online/apis/pinterest/boards/sections/pins/list/): $0.035 per call · about 25 posts per page
- [Pinterest pin comments](https://okdata.online/apis/pinterest/pins/comments/list/): $0.035 per call · about 20 comments per page
- [Pinterest comment replies](https://okdata.online/apis/pinterest/comments/replies/list/): $0.075 per call · about 20 comments per page
- [Pinterest search suggestions](https://okdata.online/apis/pinterest/keywords/related/): $0.005 per call · about 12 results per page
- [Pinterest search refinements](https://okdata.online/apis/pinterest/keywords/refinements/list/): $0.0035 per call · about 40 results per page
- [Pinterest keyword audience](https://okdata.online/apis/pinterest/keywords/audience/get/): $0.035 per call
- [Pinterest related searches' trend](https://okdata.online/apis/pinterest/keywords/related/history/): $0.0025 per call · about 5 results per page
- [Pinterest holidays and seasons](https://okdata.online/apis/pinterest/seasonal_moments/list/): $0.0025 per call · about 20 results per page
- [Pinterest interests](https://okdata.online/apis/pinterest/interests/list/): $0.0025 per call · about 20 results per page
- [Pinterest interest](https://okdata.online/apis/pinterest/interests/get/): $0.0025 per call
- [Pinterest interest pins](https://okdata.online/apis/pinterest/interests/pins/list/): $0.06 per call · about 80 posts per page
- [Pinterest trend reports](https://okdata.online/apis/pinterest/trend_reports/list/): $0.0025 per call · about 10 results per page
- [Pinterest trending topics](https://okdata.online/apis/pinterest/topics/trending/): $0.0025 per call · about 10 results per page
- [Pinterest trending product categories](https://okdata.online/apis/pinterest/product_categories/trending/): $0.0025 per call · about 60 results per page
- [Pinterest account](https://okdata.online/apis/pinterest/users/get/): $0.0035 per call
- [Pinterest account search](https://okdata.online/apis/pinterest/users/search/): $0.06 per call · about 50 accounts per page
- [Pinterest account's saved pins](https://okdata.online/apis/pinterest/users/saved_pins/list/): $0.0025 per call · about 25 posts per page
