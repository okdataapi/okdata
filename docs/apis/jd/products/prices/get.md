# JD.com price API

> The current JD.com price of one product: its ID, link and price in yuan, nothing else. For price tracking.

Canonical page: https://okdata.online/apis/jd/products/prices/get/

- **Endpoint**: `GET /v1/jd/products/prices/get`
- **ID**: `jd.products.prices.get`
- **Price**: $0.48 per call · about 1 products per page
- **Returns**: a page of about 1 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.48 and returns one page of about 1 products. Collecting 1,000 products takes about 1000 calls, $480.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `ids` | string[] | yes |  | One JD.com product ID, as a one-item list (POST with a JSON body) or a plain value in a GET. (e.g. `10239654878399`) |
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
curl -G "https://api.okdata.online/v1/jd/products/prices/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'ids=10239654878399'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/products/prices/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"ids": ["10239654878399"]},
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
const url = new URL('https://api.okdata.online/v1/jd/products/prices/get');
url.searchParams.set('ids', "10239654878399");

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
    "capability": "jd.products.prices.get",
    "ids": [
      "10239654878399"
    ]
  }
}
```

Or ask an agent that has the MCP server connected:

> Use JD.com price and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "10239654878399",
        "url": "https://item.jd.com/10239654878399.html",
        "title": "丘溯电动磨豆机咖啡豆研磨机家用小型意式研磨器",
        "price": 326,
        "original_price": null,
        "currency": "CNY",
        "sold": null,
        "rating": null,
        "reviews": 50000,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "269027491",
          "name": "上海万象城厨具专旗店",
          "url": "https://mall.jd.com/index-269027491.html"
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "jd.products.prices.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.48",
      "currency": "USD",
      "balance_after": "9.52"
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

### How much does the JD.com price API cost?

One call costs $0.48 and returns one page of about 1 products. Collecting 1,000 products takes about 1000 calls, $480.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.48.

### Do I need a JD.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from JD.com; nothing is fetched with your own JD.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if JD.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More JD.com endpoints

- [JD.com product search](https://okdata.online/apis/jd/products/search/): $0.06 per call · about 48 products per page
- [JD.com product details](https://okdata.online/apis/jd/products/get/): $0.15 per call
- [JD.com product description](https://okdata.online/apis/jd/products/description/get/): $0.06 per call
- [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/): $0.075 per call · about 24 products per page
- [JD.com trending searches](https://okdata.online/apis/jd/trends/list/): $0.007 per call · about 14 board entries per page
- [JD.com categories](https://okdata.online/apis/jd/categories/list/): $0.007 per call · about 233 results per page
- [JD.com shop](https://okdata.online/apis/jd/shops/get/): $0.005 per call
- [JD.com product questions](https://okdata.online/apis/jd/products/questions/list/): $0.005 per call · about 10 comments per page
- [JD.com answers to a question](https://okdata.online/apis/jd/questions/answers/list/): $0.005 per call · about 10 comments per page
- [JD.com product review summary](https://okdata.online/apis/jd/products/review_summary/get/): $0.035 per call
- [JD.com search suggestions](https://okdata.online/apis/jd/suggestions/list/): $0.007 per call · about 13 board entries per page
- [JD.com product reviews](https://okdata.online/apis/jd/products/reviews/list/): $0.035 per call · about 10 reviews per page
