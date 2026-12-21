# Pinduoduo category products API

> The products in one category, 20 a page: title, link, the group-buy price in yuan, the list price, pictures and the shop's name; ext has the single-buy price, the coupon price where there is one, units sold as the label shows them (mostly counted for the whole shop, so not taken as this product's sales), the shop's three rating levels (高, 中 or 低), the shop's code and the product's own category IDs. Sort by relevance (the default), best sellers or lowest price. A third-level category of the tree gives one page of 20 in Pinduoduo's order, without the shop fields.

Canonical page: https://okdata.online/apis/pinduoduo/categories/products/list/

- **Endpoint**: `GET /v1/pinduoduo/list/category_products`
- **ID**: `pinduoduo.list.category_products`
- **Price**: $0.012 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.012 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category_id` | string | yes |  | The category: an ID from pinduoduo.list.categories at any level (9975 is food) or from pinduoduo.list.selection_categories (-1 is the featured picks). Whole numbers only; an ID in neither list gives an empty page. (e.g. `9975`) |
| `sort` | string: relevance / popular / price_asc | no | `relevance` | Pinduoduo's own order (the default), best sellers first, or lowest price first. |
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
curl -G "https://api.okdata.online/v1/pinduoduo/list/category_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category_id=9975'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/list/category_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category_id": "9975"},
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/list/category_products');
url.searchParams.set('category_id', "9975");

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
    "capability": "pinduoduo.list.category_products",
    "category_id": "9975"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinduoduo category products and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1019823380561",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1019823380561",
        "title": "合味道标准杯方便面多口味海鲜风味桶装",
        "price": 14,
        "original_price": 16.9,
        "currency": "CNY",
        "sold": 278000,
        "rating": null,
        "reviews": null,
        "images": [
          "https://img.pddpic.com/gaudit-image/example.jpeg"
        ],
        "shop": {
          "id": null,
          "name": null,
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
    "capability": "pinduoduo.list.category_products",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### How much does the Pinduoduo category products API cost?

One call costs $0.012 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a Pinduoduo (拼多多) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Pinduoduo (拼多多); nothing is fetched with your own Pinduoduo (拼多多) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Pinduoduo (拼多多) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Pinduoduo (拼多多) endpoints

- [Pinduoduo Ten Billion Subsidy products](https://okdata.online/apis/pinduoduo/subsidy/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo subsidy check](https://okdata.online/apis/pinduoduo/subsidy/checks/list/): $0.012 per call · about 2 products per page
- [Pinduoduo flash sale products](https://okdata.online/apis/pinduoduo/flash_sales/products/list/): $0.06 per call · about 18 products per page
- [Pinduoduo channel sections](https://okdata.online/apis/pinduoduo/channels/list/): $0.007 per call · about 320 results per page
- [Pinduoduo channel section products](https://okdata.online/apis/pinduoduo/channels/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo live rooms](https://okdata.online/apis/pinduoduo/live/rooms/list/): $0.06 per call · about 16 results per page
- [Pinduoduo selection categories](https://okdata.online/apis/pinduoduo/categories/selection/list/): $0.007 per call · about 218 results per page
- [Pinduoduo product search](https://okdata.online/apis/pinduoduo/products/search/): $0.012 per call · about 20 products per page
- [Pinduoduo search suggestions](https://okdata.online/apis/pinduoduo/keywords/related/): $0.007 per call · about 20 results per page
- [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/): $0.007 per call · about 20 board entries per page
- [Pinduoduo category tree](https://okdata.online/apis/pinduoduo/categories/list/): $0.007 per call · about 588 results per page
- [Pinduoduo home feed](https://okdata.online/apis/pinduoduo/home/products/list/): $0.022 per call · about 20 products per page
- [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Pinduoduo shop details](https://okdata.online/apis/pinduoduo/shops/get/): $0.012 per call
- [Pinduoduo shop products](https://okdata.online/apis/pinduoduo/shops/products/list/): $0.012 per call · about 20 products per page
