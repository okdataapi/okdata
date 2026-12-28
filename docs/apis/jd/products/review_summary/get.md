# JD.com product review summary API

> A JD.com product's reviews summed up: how many there are, the average score, the positive, neutral and negative rates, and how many reviews are positive, negative, follow-ups, with photos or with videos. JD.com writes its counts rounded, such as 200万+: each count here is that figure without the plus (at least that many), and ext.labels keeps JD's wording. A product without reviews, or an ID that matches none, comes back with counts of 0.

Canonical page: https://okdata.online/apis/jd/products/review_summary/get/

- **Endpoint**: `GET /v1/jd/get/product_review_summary`
- **ID**: `jd.get.product_review_summary`
- **Price**: $0.035 per call
- **Returns**: one ReviewSummary object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.035 and returns one review_summary. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The JD.com product (SKU) ID: the number in an item.jd.com/<id>.html link. (e.g. `10239654878399`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [ReviewSummary](https://okdata.online/docs/objects/review_summary/).

| Field | Type | Description |
|---|---|---|
| `product_id` | string | The product: the offer ID on 1688, the SKU ID on JD.com, the product ID on Xiaohongshu. |
| `url` | string \| null | The product page. |
| `reviews` | integer \| null | Reviews in all, as the marketplace counts them. Where it only gives a rounded figure (JD.com writes 200万+), the figure without the plus: at least that many. |
| `rating` | number \| null | The average score, out of rating_max. |
| `rating_max` | number \| null | The top score. |
| `positive` | integer \| null | Reviews the marketplace counts as positive. |
| `positive_rate` | number \| null | The share of reviews that are positive, from 0 to 1, as the marketplace works it out. |
| `negative` | integer \| null | Reviews the marketplace counts as negative. |
| `with_images` | integer \| null | Reviews with photos. |
| `with_videos` | integer \| null | Reviews with videos. |
| `score_counts` | object \| null | Reviews by score, from 1 to rating_max, where the marketplace gives them. |
| `tags` | object \| null | The tags the marketplace sums reviews up with, and how many reviews carry each. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/jd/get/product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=10239654878399'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/get/product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "10239654878399"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/jd/get/product_review_summary');
url.searchParams.set('id', "10239654878399");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "jd.get.product_review_summary",
    "id": "10239654878399"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use JD.com product review summary and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "100012043978",
      "url": "https://item.jd.com/100012043978.html",
      "reviews": 2000000,
      "rating": 5,
      "rating_max": 5,
      "positive": 1000000,
      "positive_rate": 0.99,
      "negative": 2000,
      "with_images": 200000,
      "with_videos": 20000,
      "score_counts": null,
      "tags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "jd.get.product_review_summary",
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

### How much does the JD.com product review summary API cost?

One call costs $0.035 and returns one review_summary. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [JD.com price](https://okdata.online/apis/jd/products/prices/get/): $0.48 per call · about 1 products per page
- [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/): $0.075 per call · about 24 products per page
- [JD.com trending searches](https://okdata.online/apis/jd/trends/list/): $0.007 per call · about 14 board entries per page
- [JD.com categories](https://okdata.online/apis/jd/categories/list/): $0.007 per call · about 233 results per page
- [JD.com shop](https://okdata.online/apis/jd/shops/get/): $0.005 per call
- [JD.com product questions](https://okdata.online/apis/jd/products/questions/list/): $0.005 per call · about 10 comments per page
- [JD.com answers to a question](https://okdata.online/apis/jd/questions/answers/list/): $0.005 per call · about 10 comments per page
- [JD.com search suggestions](https://okdata.online/apis/jd/suggestions/list/): $0.007 per call · about 13 board entries per page
- [JD.com product reviews](https://okdata.online/apis/jd/products/reviews/list/): $0.035 per call · about 10 reviews per page
