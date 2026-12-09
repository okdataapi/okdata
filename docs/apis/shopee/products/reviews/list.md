# Shopee product reviews API

> Buyers' ratings of a Shopee product: stars, text, date, the variant bought and photos, all stars or one star rating at a time.

Canonical page: https://okdata.online/apis/shopee/products/reviews/list/

- **Endpoint**: `GET /v1/shopee/products/reviews/list`
- **ID**: `shopee.products.reviews.list`
- **Price**: $0.027 per call · about 20 reviews per page
- **Returns**: a page of about 20 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.027 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $1.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The Shopee product link, with the shop ID and item ID in it (i.<shop>.<item> or /product/<shop>/<item>). (e.g. `https://shopee.co.id/product/1033236584/27556328487`) |
| `rating` | string: all / 1 / 2 / 3 / 4 / 5 | no | `all` | Every star rating (the default) or only one, 1 to 5. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/shopee/products/reviews/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://shopee.co.id/product/1033236584/27556328487'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/products/reviews/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://shopee.co.id/product/1033236584/27556328487"},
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
const url = new URL('https://api.okdata.online/v1/shopee/products/reviews/list');
url.searchParams.set('url', "https://shopee.co.id/product/1033236584/27556328487");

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
    "capability": "shopee.products.reviews.list",
    "url": "https://shopee.co.id/product/1033236584/27556328487"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Shopee product reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "18803944512",
        "product_id": "27556328487",
        "rating": 5,
        "text": "Bahannya bagus, pas di HP.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-11-20T00:00:00Z",
        "author_name": null,
        "variant": "Hitam",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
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
    "capability": "shopee.products.reviews.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.027",
      "currency": "USD",
      "balance_after": "9.973"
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

### How much does the Shopee product reviews API cost?

One call costs $0.027 and returns one page of about 20 reviews. Collecting 1,000 reviews takes about 50 calls, $1.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.027.

### Do I need a Shopee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Shopee; nothing is fetched with your own Shopee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Shopee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Shopee endpoints

- [Shopee product search](https://okdata.online/apis/shopee/products/search/): $0.013 per call · about 20 products per page
- [Shopee product details](https://okdata.online/apis/shopee/products/get/): $0.003 per call
- [Shopee shop profile](https://okdata.online/apis/shopee/shops/get/): $0.0012 per call
- [Shopee shop products](https://okdata.online/apis/shopee/shops/products/list/): $0.003 per call · about 20 products per page
- [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/): $0.0012 per call · about 35 board entries per page
