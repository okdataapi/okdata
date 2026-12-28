# Kuaishou shopping board: hot products API

> The hot-products tab of Kuaishou's shopping board right now, 50 products in board order: name, price, the seller's Kuaishou user ID (kuaishou.users.get takes it), picture, the coupon or positive-review label it shows, and its heat (Kuaishou's popularity score). Kuaishou shows no sales count on this board. Items come in rank order; ext.rank (view=full) has the place.

Canonical page: https://okdata.online/apis/kuaishou/live/products/trending/

- **Endpoint**: `GET /v1/kuaishou/live/products/trending`
- **ID**: `kuaishou.live.products.trending`
- **Price**: $0.0025 per call · about 50 products per page
- **Returns**: a page of about 50 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.0025 and returns one page of about 50 products. Collecting 1,000 products takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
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
curl "https://api.okdata.online/v1/kuaishou/live/products/trending" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/live/products/trending",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/live/products/trending');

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
    "capability": "kuaishou.live.products.trending"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kuaishou shopping board: hot products and list the ten hottest products with their prices.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3853620558032",
        "url": "https://app.kwaixiaodian.com/merchant/shop/detail?id=3853620558032",
        "title": "轻量户外折叠露营椅 加厚牛津布",
        "price": 39.9,
        "original_price": null,
        "currency": "CNY",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://tx2.a.yximgs.com/bs2/image-kwaishop-product/item-example.jpg"
        ],
        "shop": {
          "id": "1724232032",
          "name": null,
          "url": null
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
    "capability": "kuaishou.live.products.trending",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Kuaishou shopping board: hot products API cost?

One call costs $0.0025 and returns one page of about 50 products. Collecting 1,000 products takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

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
- [Kuaishou shop product](https://okdata.online/apis/kuaishou/products/get/): $0.035 per call
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/): $0.012 per call
