# Mercari US item search API

> Items on Mercari US (mercari.com), the US second-hand marketplace, by keyword, 20 a page: item ID (it starts with m), title, link, main photo, price in US dollars, the price before the seller cut it (original_price) and the seller's ID; ext has the status (on_sale; trading: bought, the sale not yet complete; or sold_out), the condition (New, Like new, Good, Fair or Poor), the brand where the seller gave one and when it was listed. status=sold lists items that sold, at the price their page shows; narrow by price in whole dollars and sort by relevance, newest or price. mercari.get.product takes the ID for the description, all photos, shipping, likes and the seller's rating and sales.

Canonical page: https://okdata.online/apis/mercari/products/search/

- **Endpoint**: `GET /v1/mercari/search/products`
- **ID**: `mercari.search.products`
- **Price**: $0.028 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.028 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Search words, 1 to 120 characters; English finds the most. (e.g. `nintendo switch`) |
| `status` | string: all / on_sale / sold | no | `all` | Which items: all (the default), on_sale or sold. |
| `sort` | string: relevance / newest / price_asc / price_desc | no | `relevance` | The order: relevance (the default), newest, price_asc (cheapest first) or price_desc (dearest first). |
| `price_min` | string | no |  | Lowest price in whole US dollars. (e.g. `50`) |
| `price_max` | string | no |  | Highest price in whole US dollars, not below price_min. (e.g. `200`) |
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
curl -G "https://api.okdata.online/v1/mercari/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=nintendo switch'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/mercari/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "nintendo switch"},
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
const url = new URL('https://api.okdata.online/v1/mercari/search/products');
url.searchParams.set('query', "nintendo switch");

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
    "capability": "mercari.search.products",
    "query": "nintendo switch"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Mercari US item search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "m97620374777",
        "url": "https://www.mercari.com/us/item/m97620374777/",
        "title": "Ring Fit Adventure for Nintendo Switch (Very Good) - Ring & Game NO Leg STRAP",
        "price": 28,
        "original_price": 34,
        "currency": "USD",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://u-mercari-images.mercdn.net/photos/m97620374777_1.jpg?1797864709"
        ],
        "shop": {
          "id": "205752488",
          "name": "JrM Distribution",
          "url": "https://www.mercari.com/u/205752488/"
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
    "capability": "mercari.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### How much does the Mercari US item search API cost?

One call costs $0.028 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Mercari account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Mercari; nothing is fetched with your own Mercari account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Mercari does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Mercari endpoints

- [Mercari US item details](https://okdata.online/apis/mercari/products/get/): $0.0025 per call
