# Xiaohongshu shop product review summary API

> A Xiaohongshu shop product's reviews summed up: how many there are, the score the shop shows, reviews by star, how many are positive, negative or carry photos, how many come from returning buyers (ext), and the tags reviews are summed up with. Those counts by kind are the ones the shop shows; a kind it does not show this time is null. A product without reviews, or an ID that matches none, comes back with 0 reviews.

Canonical page: https://okdata.online/apis/xiaohongshu/shop/products/review_summary/get/

- **Endpoint**: `GET /v1/xiaohongshu/get/shop_product_review_summary`
- **ID**: `xiaohongshu.get.shop_product_review_summary`
- **Price**: $0.022 per call
- **Returns**: one ReviewSummary object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.022 and returns one review_summary. 1,000 lookups cost $22.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product ID (24 hex characters), from the shop product search. (e.g. `6441fb9a6cd6140001acf7b4`) |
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
curl -G "https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6441fb9a6cd6140001acf7b4'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6441fb9a6cd6140001acf7b4"},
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
const url = new URL('https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary');
url.searchParams.set('id', "6441fb9a6cd6140001acf7b4");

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
    "capability": "xiaohongshu.get.shop_product_review_summary",
    "id": "6441fb9a6cd6140001acf7b4"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Xiaohongshu shop product review summary and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "6441fb9a6cd6140001acf7b4",
      "url": "https://www.xiaohongshu.com/goods-detail/6441fb9a6cd6140001acf7b4",
      "reviews": 256,
      "rating": 4.5,
      "rating_max": 5,
      "positive": 245,
      "positive_rate": null,
      "negative": null,
      "with_images": 25,
      "with_videos": null,
      "score_counts": {
        "1": 0,
        "2": 0,
        "3": 0,
        "4": 15,
        "5": 241
      },
      "tags": {
        "很好用": 17,
        "质量不错": 9,
        "小巧便携": 7
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.get.shop_product_review_summary",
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

### How much does the Xiaohongshu shop product review summary API cost?

One call costs $0.022 and returns one review_summary. 1,000 lookups cost $22.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Xiaohongshu (RedNote) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Xiaohongshu (RedNote); nothing is fetched with your own Xiaohongshu (RedNote) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Xiaohongshu (RedNote) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Xiaohongshu (RedNote) endpoints

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/): $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/): $0.045 per call
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/): $0.06 per call · about 10 comments per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/): $0.022 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/): $0.035 per call · about 20 notes per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/): $0.035 per call · about 20 board entries per page
- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/): $0.045 per call · about 20 creators per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/): $0.045 per call
- [Xiaohongshu shop product search](https://okdata.online/apis/xiaohongshu/shop/products/search/): $0.022 per call · about 20 products per page
- [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/): $0.022 per call · about 20 reviews per page
- [Xiaohongshu image search](https://okdata.online/apis/xiaohongshu/images/search/): $0.022 per call · about 20 posts per page
- [Xiaohongshu comment replies](https://okdata.online/apis/xiaohongshu/comments/replies/list/): $0.035 per call · about 5 comments per page
- [Xiaohongshu topic notes](https://okdata.online/apis/xiaohongshu/topics/notes/list/): $0.035 per call · about 10 notes per page
- [Xiaohongshu topic detail](https://okdata.online/apis/xiaohongshu/topics/get/): $0.022 per call
- [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/): $0.035 per call · about 20 accounts per page
- [Xiaohongshu shop product detail](https://okdata.online/apis/xiaohongshu/shop/products/get/): $0.022 per call
- [Xiaohongshu search suggestions](https://okdata.online/apis/xiaohongshu/keywords/related/): $0.022 per call · about 10 results per page
- [Xiaohongshu video note with its video](https://okdata.online/apis/xiaohongshu/videos/get/): $0.06 per call
- [Xiaohongshu PGY keyword search index](https://okdata.online/apis/xiaohongshu/pgy/keywords/history/): $0.045 per call
- [Xiaohongshu PGY related keywords](https://okdata.online/apis/xiaohongshu/pgy/keywords/related/): $0.045 per call · about 98 results per page
- [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/): $0.045 per call
- [Xiaohongshu PGY creator note metrics](https://okdata.online/apis/xiaohongshu/pgy/creators/metrics/): $0.045 per call
- [Xiaohongshu PGY creator notes](https://okdata.online/apis/xiaohongshu/pgy/creators/notes/list/): $0.075 per call · about 8 notes per page
- [Xiaohongshu PGY creator follower history](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/history/): $0.045 per call
- [Xiaohongshu PGY similar creators](https://okdata.online/apis/xiaohongshu/pgy/creators/related/): $0.045 per call · about 4 creators per page
- [Xiaohongshu PGY trending notes](https://okdata.online/apis/xiaohongshu/pgy/notes/trending/): $0.045 per call · about 34 notes per page
- [Xiaohongshu PGY creator costs and summary](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/metrics/): $0.045 per call
- [Xiaohongshu PGY creator follower quality](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/metrics/): $0.045 per call
- [Xiaohongshu PGY creator core figures history](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/history/): $0.045 per call
- [Xiaohongshu PGY note figures](https://okdata.online/apis/xiaohongshu/pgy/notes/get/): $0.045 per call
- [Xiaohongshu low-follower breakout notes](https://okdata.online/apis/xiaohongshu/notes/breakouts/list/): $0.016 per call · about 50 posts per page
- [RedNote video transcript](https://okdata.online/apis/xiaohongshu/videos/transcript/get/): $0.095 per call
- [RedNote image note text](https://okdata.online/apis/xiaohongshu/notes/text/get/): $0.075 per call
- [RedNote video on-screen text](https://okdata.online/apis/xiaohongshu/videos/screen_text/get/): $0.06 per call
- [RedNote image note files](https://okdata.online/apis/xiaohongshu/notes/media/get/): $0.06 per call
- [RedNote video note files](https://okdata.online/apis/xiaohongshu/videos/media/get/): $0.06 per call
- [Xiaohongshu home feed](https://okdata.online/apis/xiaohongshu/home/notes/list/): $0.022 per call · about 20 notes per page
- [Xiaohongshu PGY live sellers](https://okdata.online/apis/xiaohongshu/pgy/live_creators/search/): $0.045 per call · about 20 creators per page
- [Xiaohongshu AI answer](https://okdata.online/apis/xiaohongshu/ai_answers/get/): $0.19 per call
- [Xiaohongshu hot accounts board](https://okdata.online/apis/xiaohongshu/users/trending/): $0.022 per call · about 50 accounts per page
- [Xiaohongshu creator inspirations](https://okdata.online/apis/xiaohongshu/inspirations/list/): $0.022 per call · about 30 results per page
- [Xiaohongshu shop: related products](https://okdata.online/apis/xiaohongshu/shop/products/related/): $0.022 per call · about 20 products per page
- [Xiaohongshu PGY note components](https://okdata.online/apis/xiaohongshu/pgy/notes/components/get/): $0.045 per call
- [Xiaohongshu hot searches](https://okdata.online/apis/xiaohongshu/hot_searches/list/): $0.012 per call · about 20 board entries per page
