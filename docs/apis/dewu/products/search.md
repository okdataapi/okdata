# Dewu product search API

> Dewu (POIZON) products by keyword, style number or brand, in Chinese or English, 20 a page and about 1,200 a search at most, from POIZON, Dewu's international site: product ID (POIZON's own, not the SPU ID of Dewu China), English title, link, main photo, the lowest price across sizes in Korean won (KRW) and the units sold the site shows (rounded when large); ext has the style number (货号), brand and its ID, the category and its path, and the release date. Sort by the site's own order, best selling, newest release or price. A word that matches nothing still returns other products. dewu.get.product_sizes takes the ID for each size's price and the SPU ID that dewu.get.product prices in yuan.

Canonical page: https://okdata.online/apis/dewu/products/search/

- **Endpoint**: `GET /v1/dewu/search/products`
- **ID**: `dewu.search.products`
- **Price**: $0.022 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.022 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Search words, a style number such as DD1391-100 or a brand, 1 to 120 characters, in Chinese or English. (e.g. `空军一号`) |
| `sort` | string: recommended / best_selling / newest / price_asc / price_desc | no | `recommended` | The order: recommended (the default, the site's own order), best_selling, newest (latest release first), price_asc (cheapest first) or price_desc (dearest first). |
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
curl -G "https://api.okdata.online/v1/dewu/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=空军一号'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dewu/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "空军一号"},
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
const url = new URL('https://api.okdata.online/v1/dewu/search/products');
url.searchParams.set('query', "空军一号");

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
    "capability": "dewu.search.products",
    "query": "空军一号"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dewu product search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "60914373",
        "url": "https://kr.poizon.com/product/nike-air-force-1-low-time-capsule-pack-60914373",
        "title": "Nike Air Force 1 Low Time Capsule Pack",
        "price": 618217,
        "original_price": null,
        "currency": "KRW",
        "sold": 6100,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn-img.poizonapp.com/pro-img/origin-img/20251206/ae737c1109c647c38dbf70bd699077b4.jpg"
        ],
        "shop": {
          "id": null,
          "name": null,
          "url": null
        },
        "ext": {
          "article_number": "CT1620-100",
          "brand": "Nike",
          "brand_id": "144",
          "category": "Skate Shoes",
          "category_path": [
            "Shoes",
            "Trendy Sneakers & Casual Shoes",
            "Skate Shoes"
          ],
          "released_at": "2019-08-15"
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
    "capability": "dewu.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### How much does the Dewu product search API cost?

One call costs $0.022 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Dewu (得物, POIZON) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dewu (得物, POIZON); nothing is fetched with your own Dewu (得物, POIZON) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dewu (得物, POIZON) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dewu (得物, POIZON) endpoints

- [Dewu product price summary](https://okdata.online/apis/dewu/products/get/): $0.012 per call
- [Dewu product details and size prices](https://okdata.online/apis/dewu/products/sizes/get/): $0.0025 per call
