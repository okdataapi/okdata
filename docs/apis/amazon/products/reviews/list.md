# Amazon product reviews API

> Customer reviews of an Amazon product: stars, title and text, date, the variant bought, photos, helpful votes and whether the purchase is verified.

Canonical page: https://okdata.online/apis/amazon/products/reviews/list/

- **Endpoint**: `GET /v1/amazon/products/reviews/list`
- **ID**: `amazon.products.reviews.list`
- **Price**: $0.022 per call · about 10 reviews per page
- **Returns**: a page of about 10 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.022 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $2.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ASIN: the 10-character product ID after /dp/ in an Amazon link. (e.g. `B0GTS6KPPB`) |
| `country` | string: US / GB / DE / FR / IT / ES / NL / BE / PL / SE / CA / MX / BR / AU / JP / IN / SG / AE / SA / TR / EG / CN | no | `US` | The Amazon store, by country: US (amazon.com, the default), GB (amazon.co.uk), DE, JP and others. Prices come in that store's currency. |
| `sort` | string: top / recent | no | `top` | Most helpful first (the default) or newest first. Amazon now shows signed-out visitors one fixed set: the up to 10 reviews on the product page, and it ignores the order asked for (checked 2026-11-18: top and recent gave the same 10), so one call gets all there is and a second order adds nothing. There is no next page and no star filter; for critical reviews, keep ratings of 3 or less from that set. |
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
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/amazon/products/reviews/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=B0GTS6KPPB'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/amazon/products/reviews/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "B0GTS6KPPB"},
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
const url = new URL('https://api.okdata.online/v1/amazon/products/reviews/list');
url.searchParams.set('id', "B0GTS6KPPB");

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
    "capability": "amazon.products.reviews.list",
    "id": "B0GTS6KPPB"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Amazon product reviews, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "RN4EGGWSUQC0X",
        "product_id": "B0GTS6KPPB",
        "rating": 5,
        "text": "Great espresso! Makes amazing espresso, especially for the size.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-10-09T00:00:00Z",
        "author_name": "Daryl S.",
        "variant": "Color: Ridge Black",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
        "verified_purchase": true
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
    "capability": "amazon.products.reviews.list",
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

### How much does the Amazon product reviews API cost?

One call costs $0.022 and returns one page of about 10 reviews. Collecting 1,000 reviews takes about 100 calls, $2.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Amazon account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Amazon; nothing is fetched with your own Amazon account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Amazon does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Amazon endpoints

- [Amazon product search](https://okdata.online/apis/amazon/products/search/): $0.022 per call · about 48 products per page
- [Amazon product details](https://okdata.online/apis/amazon/products/get/): $0.022 per call
- [Amazon Best Sellers](https://okdata.online/apis/amazon/bestsellers/list/): $0.022 per call · about 50 products per page
- [Amazon category products](https://okdata.online/apis/amazon/categories/products/list/): $0.035 per call · about 48 products per page
- [Amazon product offers](https://okdata.online/apis/amazon/products/offers/list/): $0.016 per call · about 10 results per page
- [Amazon seller products](https://okdata.online/apis/amazon/sellers/products/list/): $0.022 per call · about 16 products per page
- [Amazon product stock](https://okdata.online/apis/amazon/products/stock/get/): $0.016 per call
- [Amazon keyword search volume](https://okdata.online/apis/amazon/keywords/volume/list/): $0.028 per call · about 20 results per page
- [Amazon product ranked keywords](https://okdata.online/apis/amazon/products/keywords/list/): $0.60 per call · about 20 results per page
- [Amazon shared keywords of products](https://okdata.online/apis/amazon/keywords/intersections/list/): $0.028 per call · about 100 results per page
- [Amazon seller feedback](https://okdata.online/apis/amazon/sellers/reviews/list/): $0.0035 per call · about 5 reviews per page
- [Amazon creator storefront](https://okdata.online/apis/amazon/creators/storefront/get/): $0.005 per call
- [Amazon Today's Deals](https://okdata.online/apis/amazon/deals/list/): $0.0025 per call · about 30 products per page
- [Amazon search suggestions](https://okdata.online/apis/amazon/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Amazon Best Sellers categories](https://okdata.online/apis/amazon/bestsellers/categories/list/): $0.0025 per call · about 40 results per page
- [Amazon product review summary](https://okdata.online/apis/amazon/products/review_summary/get/): $0.035 per call
- [Amazon seller profile](https://okdata.online/apis/amazon/sellers/get/): $0.0025 per call
