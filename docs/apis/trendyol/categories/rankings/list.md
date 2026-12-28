# Trendyol category top 100 API

> Trendyol's top 100 products in one category, 20 a page over 5 pages: best sellers (the default), most viewed, most saved or most rated. Each has its place on the list (ext.rank), title, price in lira and, when it is discounted, the original price, star rating, number of reviews, brand, the seller's ID, every photo, stock and delivery marks; ext.badges has rank_increased for products moving up.

Canonical page: https://okdata.online/apis/trendyol/categories/rankings/list/

- **Endpoint**: `GET /v1/trendyol/list/category_rankings`
- **ID**: `trendyol.list.category_rankings`
- **Price**: $0.009 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.009 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.45 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category_id` | string | yes |  | The category ID: a category row of trendyol.list.search_filters, or ext.web_category_id on trendyol.get.product. (e.g. `164462`) |
| `board` | string: best_seller / most_viewed / most_saved / most_rated | no | `best_seller` | The list: best_seller (the default), most_viewed, most_saved or most_rated. |
| `gender` | string: women / men | no |  | Women's or men's list, in categories that have both (clothes, shoes); the women's when left out. |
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
curl -G "https://api.okdata.online/v1/trendyol/list/category_rankings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category_id=164462'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/list/category_rankings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category_id": "164462"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/list/category_rankings');
url.searchParams.set('category_id', "164462");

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
    "capability": "trendyol.list.category_rankings",
    "category_id": "164462"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Trendyol category top 100 and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "33126417",
        "url": "https://www.trendyol.com/p-33126417",
        "title": "Kmx-3608 El Mikseri",
        "price": 597.35,
        "original_price": 699,
        "currency": "TRY",
        "sold": null,
        "rating": 4.29,
        "reviews": 16851,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "1271389",
          "name": "TREND FIRSAT",
          "url": "https://www.trendyol.com/sr?mid=1271389"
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
    "capability": "trendyol.list.category_rankings",
    "result_status": "complete",
    "billing": {
      "amount": "0.009",
      "currency": "USD",
      "balance_after": "9.991"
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

### How much does the Trendyol category top 100 API cost?

One call costs $0.009 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.45 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.009.

### Do I need a Trendyol account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Trendyol; nothing is fetched with your own Trendyol account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Trendyol does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Trendyol endpoints

- [Trendyol product search](https://okdata.online/apis/trendyol/products/search/): $0.022 per call · about 36 products per page
- [Trendyol product details](https://okdata.online/apis/trendyol/products/get/): $0.0025 per call
- [Trendyol sellers of a product](https://okdata.online/apis/trendyol/products/offers/list/): $0.0025 per call · about 30 products per page
- [Trendyol product reviews](https://okdata.online/apis/trendyol/products/reviews/list/): $0.022 per call · about 30 reviews per page
- [Trendyol search filters](https://okdata.online/apis/trendyol/filters/list/): $0.007 per call · about 200 results per page
- [Trendyol store profile](https://okdata.online/apis/trendyol/shops/get/): $0.009 per call
- [Trendyol store products](https://okdata.online/apis/trendyol/shops/products/list/): $0.022 per call · about 36 products per page
- [Trendyol category and brand products](https://okdata.online/apis/trendyol/categories/products/list/): $0.022 per call · about 36 products per page
- [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/): $0.007 per call · about 10 board entries per page
- [Trendyol bought together](https://okdata.online/apis/trendyol/products/bought_together/list/): $0.009 per call · about 20 products per page
- [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/): $0.007 per call · about 20 reviews per page
- [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/): $0.007 per call · about 19 results per page
- [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/): $0.035 per call
- [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/): $0.012 per call · about 20 results per page
- [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/): $0.009 per call · about 20 products per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/): $0.007 per call · about 20 reviews per page
