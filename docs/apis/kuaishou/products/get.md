# Kuaishou shop product API

> One Kuaishou shop (小店) product by its ID or app.kwaixiaodian.com link: title, link, price in yuan (and the struck-through price when there is one), units sold and how many reviewed it, the main picture, and its shop's seller ID, name and link (shop.id is what kuaishou.get.shop takes). Kuaishou rounds large counts (237.6万): ext.sold_estimated and ext.reviews_estimated are true when it did. ext also has the selling points, short quotes from reviews (the text only), and the shop's logo, experience score with its level, and its sales and followers as Kuaishou words them (1564.3万). No price per variant, no stock and no rating. The product ID is the id of a kuaishou.live.products.trending row.

Canonical page: https://okdata.online/apis/kuaishou/products/get/

- **Endpoint**: `GET /v1/kuaishou/get/product`
- **ID**: `kuaishou.get.product`
- **Price**: $0.035 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.035 and returns one product. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product ID (digits: the id of a kuaishou.live.products.trending row), or its app.kwaixiaodian.com link. (e.g. `3853620558032`) |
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
curl -G "https://api.okdata.online/v1/kuaishou/get/product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3853620558032'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/get/product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3853620558032"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/kuaishou/get/product');
url.searchParams.set('id', "3853620558032");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "kuaishou.get.product",
    "id": "3853620558032"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kuaishou shop product and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "kuaishou.get.product",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Kuaishou shop product API cost?

One call costs $0.035 and returns one product. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Kuaishou account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Kuaishou; nothing is fetched with your own Kuaishou account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Kuaishou does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Kuaishou endpoints

- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/): $0.022 per call · about 10 videos per page
- [Kuaishou video detail](https://okdata.online/apis/kuaishou/videos/get/): $0.0025 per call
- [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/): $0.022 per call
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/): $0.022 per call · about 20 accounts per page
- [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/): $0.022 per call · about 20 videos per page
- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/): $0.0025 per call · about 51 board entries per page
- [Kuaishou account live status](https://okdata.online/apis/kuaishou/live/users/get/): $0.0025 per call
- [Kuaishou live boards](https://okdata.online/apis/kuaishou/live/rooms/trending/): $0.0025 per call · about 50 results per page
- [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/): $0.0025 per call · about 50 products per page
- [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/): $0.06 per call
- [Kuaishou video files](https://okdata.online/apis/kuaishou/videos/media/get/): $0.0025 per call
- [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/): $0.0025 per call · about 50 board entries per page
- [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/): $0.0025 per call · about 25 results per page
- [Kuaishou live room search](https://okdata.online/apis/kuaishou/live/search/): $0.022 per call · about 10 results per page
- [Kuaishou hot people board](https://okdata.online/apis/kuaishou/users/trending/): $0.0025 per call · about 50 accounts per page
- [Kuaishou featured feed](https://okdata.online/apis/kuaishou/home/videos/list/): $0.0025 per call · about 4 videos per page
- [Kuaishou music search](https://okdata.online/apis/kuaishou/music/search/): $0.022 per call · about 48 results per page
- [Kuaishou picture post search](https://okdata.online/apis/kuaishou/images/search/): $0.022 per call · about 20 posts per page
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/): $0.012 per call
