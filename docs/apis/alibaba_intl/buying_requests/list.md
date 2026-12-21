# Alibaba.com buying requests (RFQs) API

> Buying requests (RFQs) importers post on Alibaba.com for suppliers to quote, 20 a page: the product wanted and the request text, quantity and unit, the buyer's country, when it went up, quote slots left and Alibaba's quality stars. Filter by keyword, buyer country, category, language, quantity and how recent. Buyers stay anonymous.

Canonical page: https://okdata.online/apis/alibaba_intl/buying_requests/list/

- **Endpoint**: `GET /v1/alibaba_intl/list/buying_requests`
- **ID**: `alibaba_intl.list.buying_requests`
- **Price**: $0.06 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | no |  | Words in English for the product wanted. (e.g. `cnc lathe`) |
| `buyer_country` | string | no |  | Only buyers in this country. A two-letter code, such as US, DE or IN. (e.g. `US`) |
| `category_id` | string | no |  | Only requests in this top-level category: an Alibaba.com category ID (digits). (e.g. `201218604`) |
| `language` | string: en / es / pt / fr / ru / it / de / ja / ko | no |  | Only requests written in this language. |
| `posted_within` | string: 1h / 3h / 12h / 24h / 3d / 7d | no |  | Only requests posted within this time. |
| `quantity_min` | integer | no |  | At least this quantity wanted. (e.g. `100`) |
| `quantity_max` | integer | no |  | At most this quantity wanted. (e.g. `10000`) |
| `has_attachments` | boolean | no | `false` | Only requests with files attached (drawings, specs). |
| `sort` | string: relevance / newest | no | `relevance` | relevance (default) or newest first. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Post](https://okdata.online/docs/objects/post/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Post ID on the platform. |
| `url` | string | Link to the post. |
| `type` | string | What kind of post it is. |
| `title` | string \| null | Title, where the platform has one (videos, notes, articles). |
| `text` | string | Caption, body or description as plain text; articles come as Markdown. |
| `lang` | string \| null | Language code, as reported or detected. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC; null only where the platform gives no time (wechat_mp.articles.metrics, wechat_channels.videos.metrics, youtube.channels.videos.list with type=short) or left it out of an answer (youtube.videos.get now and then), then listed in meta.unavailable. Never an empty string. |
| `author` | AccountRef | Who posted it. |
| `metrics` | Metrics | Counts at fetch time; a count the platform hides is null. |
| `images` | string[] \| null | Image URLs for image posts and notes. |
| `hashtags` | string[] \| null | Hashtags or topics, without the # sign. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/alibaba_intl/list/buying_requests" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/list/buying_requests",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/alibaba_intl/list/buying_requests');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "alibaba_intl.list.buying_requests"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Alibaba.com buying requests (RFQs) and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1847911482",
        "url": "https://sourcing.alibaba.com/rfq_detail.htm?p=ID1HWS1ro1jHjIC2ajy4AtB",
        "type": "text",
        "title": "mini desktop cnc lathe machine",
        "text": "We are interested in a mini desktop CNC lathe with a bar puller. Our workpieces are Teflon.",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "",
          "username": null,
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": null,
          "likes": null,
          "comments": null,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": [
          "https://sc04.alicdn.com/kf/Sd49a308b3c5e4b86a9fd976b9eb11fcaY.jpg"
        ],
        "hashtags": null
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
    "capability": "alibaba_intl.list.buying_requests",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.likes": "platform",
      "metrics.comments": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Alibaba.com buying requests (RFQs) API cost?

One call costs $0.06 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Alibaba.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Alibaba.com; nothing is fetched with your own Alibaba.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Alibaba.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Alibaba.com endpoints

- [Alibaba.com buying request details](https://okdata.online/apis/alibaba_intl/buying_requests/get/): $0.0025 per call
- [Alibaba.com related products](https://okdata.online/apis/alibaba_intl/products/related/): $0.06 per call · about 100 products per page
- [Alibaba.com customizable products](https://okdata.online/apis/alibaba_intl/products/customizable/list/): $0.06 per call · about 120 products per page
- [Alibaba.com search by image](https://okdata.online/apis/alibaba_intl/products/search_by_image/): $0.007 per call · about 20 products per page
- [Alibaba.com shipping estimate](https://okdata.online/apis/alibaba_intl/products/shipping/get/): $0.035 per call
- [Alibaba.com supplier search](https://okdata.online/apis/alibaba_intl/suppliers/search/): $0.035 per call · about 20 results per page
- [Alibaba.com top suppliers in a category](https://okdata.online/apis/alibaba_intl/suppliers/top/list/): $0.06 per call · about 20 results per page
- [Alibaba.com supplier reviews](https://okdata.online/apis/alibaba_intl/suppliers/reviews/list/): $0.045 per call · about 20 reviews per page
- [Alibaba.com supplier profile](https://okdata.online/apis/alibaba_intl/suppliers/get/): $0.0025 per call
- [Alibaba.com supplier products](https://okdata.online/apis/alibaba_intl/suppliers/products/list/): $0.028 per call · about 16 products per page
- [Alibaba.com product search](https://okdata.online/apis/alibaba_intl/products/search/): $0.005 per call · about 48 products per page
- [Alibaba.com product details](https://okdata.online/apis/alibaba_intl/products/get/): $0.0025 per call
- [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/): $0.016 per call · about 20 reviews per page
- [Alibaba.com categories](https://okdata.online/apis/alibaba_intl/categories/list/): $0.007 per call · about 50 results per page
- [Alibaba.com products in a category](https://okdata.online/apis/alibaba_intl/categories/products/list/): $0.06 per call · about 48 products per page
- [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/): $0.007 per call · about 10 results per page
- [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/): $0.007 per call · about 18 board entries per page
