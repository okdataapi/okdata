# Zhuanzhuan inspected listing search API

> Zhuanzhuan's officially inspected second-hand listings by keyword, 16 a page: title, link, price after the platform's discount and the listed price, condition (95新…), the key specs and tags, pictures, the model ID and whether it is sold; filter by category, condition and price, sort by price. One listing with its inspection report: zhuanzhuan.get.product.

Canonical page: https://okdata.online/apis/zhuanzhuan/products/search/

- **Endpoint**: `GET /v1/zhuanzhuan/search/products`
- **ID**: `zhuanzhuan.search.products`
- **Price**: $0.06 per call · about 16 products per page
- **Returns**: a page of about 16 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 16 products. Collecting 1,000 products takes about 63 calls, $3.78 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | What to look for, such as iPhone 15 Pro, MacBook or Switch; up to 80 characters. (e.g. `iPhone 15 Pro`) |
| `category_id` | string | no |  | A category ID, such as 101 for phones or 119 for tablets: the category_id of a listing. (e.g. `101`) |
| `condition` | string: 99 / 95 / 90 / 80 / 70 | no |  | Condition: 99 for 99% new (99新) down to 70 for 70% new; every condition when left out. Graded categories such as game consoles have none, so they answer no listings with it. |
| `price_min` | string | no |  | Lowest price in yuan, after discounts, inclusive. (e.g. `2000`) |
| `price_max` | string | no |  | Highest price in yuan, after discounts, inclusive. (e.g. `4000`) |
| `sort` | string: default / price_asc / price_desc | no | `default` | Zhuanzhuan's order (the default), or by price, lowest or highest first. |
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
curl -G "https://api.okdata.online/v1/zhuanzhuan/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=iPhone 15 Pro'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "iPhone 15 Pro"},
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
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/search/products');
url.searchParams.set('query', "iPhone 15 Pro");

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
    "capability": "zhuanzhuan.search.products",
    "query": "iPhone 15 Pro"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhuanzhuan inspected listing search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2134947309816189953",
        "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953",
        "title": "95新 iPhone 15 Pro 128G 黑色钛金属 国行 全网通",
        "price": 3208,
        "original_price": 3348,
        "currency": "CNY",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "1526102172100465664",
          "name": "九**一",
          "url": "https://act.zhuanzhuan.com/platform/zz-platform-pages/profilePage?userUid=1526102172100465664"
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
    "capability": "zhuanzhuan.search.products",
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

### How much does the Zhuanzhuan inspected listing search API cost?

One call costs $0.06 and returns one page of about 16 products. Collecting 1,000 products takes about 63 calls, $3.78 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Zhuanzhuan (转转) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhuanzhuan (转转); nothing is fetched with your own Zhuanzhuan (转转) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhuanzhuan (转转) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhuanzhuan (转转) endpoints

- [Zhuanzhuan listing and inspection report](https://okdata.online/apis/zhuanzhuan/products/get/): $0.035 per call
- [Zhuanzhuan seller](https://okdata.online/apis/zhuanzhuan/sellers/get/): $0.012 per call
- [Zhuanzhuan seller listings](https://okdata.online/apis/zhuanzhuan/sellers/products/list/): $0.06 per call · about 16 products per page
- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/): $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/): $0.035 per call · about 2 results per page
- [Zhuanzhuan model buyer reviews](https://okdata.online/apis/zhuanzhuan/models/reviews/list/): $0.035 per call · about 23 reviews per page
- [Zhuanzhuan gold trade-in price](https://okdata.online/apis/zhuanzhuan/gold/price/get/): $0.035 per call
- [Zhuanzhuan search hot words](https://okdata.online/apis/zhuanzhuan/trends/list/): $0.007 per call · about 20 board entries per page
- [Zhuanzhuan model purchases](https://okdata.online/apis/zhuanzhuan/models/deals/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan model inspection records](https://okdata.online/apis/zhuanzhuan/models/inspections/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan completed trade-ins](https://okdata.online/apis/zhuanzhuan/trade_in/deals/list/): $0.06 per call · about 10 results per page
- [Zhuanzhuan trade-in market](https://okdata.online/apis/zhuanzhuan/trade_in/market/list/): $0.06 per call · about 20 results per page
- [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/): $0.06 per call · about 4000 results per page
- [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/): $0.035 per call
- [Zhuanzhuan hot trade-in models](https://okdata.online/apis/zhuanzhuan/trade_in/models/trending/): $0.06 per call · about 10 results per page
- [Zhuanzhuan faults that lower trade-in prices](https://okdata.online/apis/zhuanzhuan/trade_in/defects/list/): $0.06 per call · about 8 results per page
- [Zhuanzhuan best-selling models](https://okdata.online/apis/zhuanzhuan/bestsellers/list/): $0.06 per call · about 20 results per page
- [Zhuanzhuan new arrivals](https://okdata.online/apis/zhuanzhuan/products/new/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan same model on sale](https://okdata.online/apis/zhuanzhuan/products/offers/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan categories, brands and models](https://okdata.online/apis/zhuanzhuan/categories/list/): $0.007 per call · about 100 results per page
