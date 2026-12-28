# Zhuanzhuan model buyer reviews API

> Buyer reviews of one model on Zhuanzhuan, about 20 a page: stars, time, the buyer's name as the platform masks it, the listing bought (variant), the text where written (most buyers leave only stars and tags), pictures and likes; ext has the tags, any videos and the scores for delivery, description and service.

Canonical page: https://okdata.online/apis/zhuanzhuan/models/reviews/list/

- **Endpoint**: `GET /v1/zhuanzhuan/list/model_reviews`
- **ID**: `zhuanzhuan.list.model_reviews`
- **Price**: $0.035 per call · about 23 reviews per page
- **Returns**: a page of about 23 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.035 and returns one page of about 23 reviews. Collecting 1,000 reviews takes about 44 calls, $1.54 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The model ID, as zhuanzhuan.search.models or a listing (ext.model_id) gives it. (e.g. `129387`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Review](https://okdata.online/docs/objects/review/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Review ID. |
| `product_id` | string | ID of the product reviewed. |
| `rating` | number \| null | Stars, 1 to 5. |
| `text` | string | Review text; empty when the buyer left only stars. |
| `translation` | string \| null | The review in English, as the store translates it; null where the store gives no translation. |
| `published_at` | string \| null | When it was posted, ISO 8601 in UTC (a day for platforms that show only the date). |
| `author_name` | string \| null | Reviewer name as the shop shows it, often masked. |
| `variant` | string \| null | The variant bought. |
| `images` | string[] \| null | Photos attached to the review. |
| `likes` | integer \| null | Likes on the review. |
| `verified_purchase` | boolean \| null | Whether the shop marks it as a verified purchase. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/zhuanzhuan/list/model_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=129387'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/list/model_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "129387"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/list/model_reviews');
url.searchParams.set('id', "129387");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rating, row.text.slice(0, 80));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "zhuanzhuan.list.model_reviews",
    "id": "129387"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhuanzhuan model buyer reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1619825",
        "product_id": "129387",
        "rating": 5,
        "text": "非常不错",
        "translation": null,
        "published_at": "2026-07-27T14:10:24Z",
        "author_name": "靓**8",
        "variant": "全新仅拆封 iPhone 15 128G 黑色",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 76,
        "verified_purchase": null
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
    "capability": "zhuanzhuan.list.model_reviews",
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

### How much does the Zhuanzhuan model buyer reviews API cost?

One call costs $0.035 and returns one page of about 23 reviews. Collecting 1,000 reviews takes about 44 calls, $1.54 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a Zhuanzhuan (转转) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhuanzhuan (转转); nothing is fetched with your own Zhuanzhuan (转转) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhuanzhuan (转转) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhuanzhuan (转转) endpoints

- [Zhuanzhuan inspected listing search](https://okdata.online/apis/zhuanzhuan/products/search/): $0.06 per call · about 16 products per page
- [Zhuanzhuan listing and inspection report](https://okdata.online/apis/zhuanzhuan/products/get/): $0.035 per call
- [Zhuanzhuan seller](https://okdata.online/apis/zhuanzhuan/sellers/get/): $0.012 per call
- [Zhuanzhuan seller listings](https://okdata.online/apis/zhuanzhuan/sellers/products/list/): $0.06 per call · about 16 products per page
- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/): $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/): $0.035 per call · about 2 results per page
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
