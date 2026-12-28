# An eBay seller's sold items API

> What one eBay seller sold, read from the feedback on its sales, 100 a page: each item's title, link and the price it sold for, how long ago (ext.sold: Past month, Past 6 months…), and the median, lowest and highest sale price on the page (ext). Only sales whose title has some words, or from the last 1, 6 or 12 months, if asked. Buyers are not passed on.

Canonical page: https://okdata.online/apis/ebay/sellers/sold/list/

- **Endpoint**: `GET /v1/ebay/list/seller_sold_products`
- **ID**: `ebay.list.seller_sold_products`
- **Price**: $0.005 per call · about 100 products per page
- **Returns**: a page of about 100 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.005 and returns one page of about 100 products. Collecting 1,000 products takes about 10 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `seller` | string | yes |  | The seller's eBay user name (not the store's display name). (e.g. `musicmagpie`) |
| `query` | string | no |  | Only sales whose title has these words. (e.g. `blu-ray`) |
| `period` | string: all / 1m / 6m / 12m | no | `all` | All sales (the default), or those of the last 1, 6 or 12 months. |
| `domain` | string: ebay.com / ebay.co.uk / ebay.de / ebay.fr / ebay.it / ebay.es / ebay.com.au / ebay.ca | no | `ebay.com` | Which eBay site: ebay.com (the default), ebay.co.uk, ebay.de, ebay.fr, ebay.it, ebay.es, ebay.com.au or ebay.ca. |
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
curl -G "https://api.okdata.online/v1/ebay/list/seller_sold_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'seller=musicmagpie'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ebay/list/seller_sold_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"seller": "musicmagpie"},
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
const url = new URL('https://api.okdata.online/v1/ebay/list/seller_sold_products');
url.searchParams.set('seller', "musicmagpie");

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
    "capability": "ebay.list.seller_sold_products",
    "seller": "musicmagpie"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use An eBay seller's sold items and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "398334948909",
        "url": "https://www.ebay.com/itm/398334948909",
        "title": "Vtg Kodak Pony 135 Model B 35mm Film Camera",
        "price": 45.99,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "flip2gold",
          "name": "flip2gold",
          "url": "https://www.ebay.com/usr/flip2gold"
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
    "capability": "ebay.list.seller_sold_products",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### How much does the An eBay seller's sold items API cost?

One call costs $0.005 and returns one page of about 100 products. Collecting 1,000 products takes about 10 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a eBay account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from eBay; nothing is fetched with your own eBay account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if eBay does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More eBay endpoints

- [eBay listing search](https://okdata.online/apis/ebay/products/search/): $0.0035 per call · about 20 products per page
- [eBay listing details](https://okdata.online/apis/ebay/products/get/): $0.0025 per call
- [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/): $0.0035 per call · about 20 products per page
- [eBay seller profile](https://okdata.online/apis/ebay/sellers/get/): $0.0025 per call
- [eBay search suggestions](https://okdata.online/apis/ebay/suggestions/list/): $0.007 per call · about 10 board entries per page
- [eBay seller feedback](https://okdata.online/apis/ebay/sellers/reviews/list/): $0.0025 per call · about 25 reviews per page
