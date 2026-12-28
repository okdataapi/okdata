# Kuaishou shop profile API

> One Kuaishou shop (小店) by its seller's user ID or link: name, link, logo, followers, its experience score (ratings.店铺体验分, out of 5) and the tags buyers gave it; ext has the score's level (优秀), the shop's stars, total units sold, repeat buyers as Kuaishou words them (273.3万), how many buyers gave each tag, and what people search for in the shop. Kuaishou rounds the sales and follower counts: ext.sold_estimated and ext.followers_estimated are true when it did. An account without a shop comes back not found. The seller ID is a product's shop.id (kuaishou.get.product), the same as the user ID kuaishou.get.user takes.

Canonical page: https://okdata.online/apis/kuaishou/shops/get/

- **Endpoint**: `GET /v1/kuaishou/get/shop`
- **ID**: `kuaishou.get.shop`
- **Price**: $0.012 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The seller's user ID (digits: a product's shop.id), or the shop's app.kwaixiaodian.com link. (e.g. `1724232032`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Shop](https://okdata.online/docs/objects/shop/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Shop or supplier ID: the seller ID on Taobao, the member ID (b2b-…) on 1688. |
| `url` | string \| null | Shop page. |
| `name` | string | Shop or company name. |
| `logo_url` | string \| null | Shop logo. |
| `location` | string \| null | Where it is, as the marketplace shows it. |
| `followers` | integer \| null | People who follow or saved the shop. |
| `ratings` | object \| null | The marketplace's ratings for the shop, by the name it shows, as numbers (5.0, 4.7). |
| `tags` | string[] \| null | Labels the marketplace puts on the shop: factory, flagship, years on the platform, services. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/kuaishou/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1724232032'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1724232032"},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/get/shop');
url.searchParams.set('id', "1724232032");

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
    "capability": "kuaishou.get.shop",
    "id": "1724232032"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kuaishou shop profile and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "b2b-2222843280068b7e78",
      "url": "https://shop425752538.taobao.com",
      "name": "徐州朗安玻璃制品有限公司",
      "logo_url": null,
      "location": "江苏 铜山县",
      "followers": 67063,
      "ratings": {
        "综合体验": 4.7
      },
      "tags": [
        "源头工厂"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "kuaishou.get.shop",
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

### How much does the Kuaishou shop profile API cost?

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Kuaishou shop product](https://okdata.online/apis/kuaishou/products/get/): $0.035 per call
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/): $0.035 per call · about 10 reviews per page
