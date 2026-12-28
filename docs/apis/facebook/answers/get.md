# Facebook Answers page API

> A Facebook Answers page (facebook.com/fb-answers/…), Facebook's summary of what people in public groups say about a topic, by its link: the summary and each section in Markdown (ai_overview; [n] is organic result n), the group posts and comments it cites (organic: the group's name, the text and the link), and the related topics (related_searches, with their links in ext.related, view=full). Who wrote the posts is left out.

Canonical page: https://okdata.online/apis/facebook/answers/get/

- **Endpoint**: `GET /v1/facebook/get/answer`
- **ID**: `facebook.get.answer`
- **Price**: $0.005 per call
- **Returns**: one Serp object (`data.item`)
- **Status**: preview
- **Good for**: Word of mouth, Content research

## Price

One call costs $0.005 and returns one serp. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The Facebook Answers page link (facebook.com/fb-answers/<topic>/). (e.g. `https://www.facebook.com/fb-answers/peugeot-u1108-error-code/`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Serp](https://okdata.online/docs/objects/serp/).

| Field | Type | Description |
|---|---|---|
| `query` | string | The search as asked. |
| `page` | integer | Which page this is, from 1. |
| `total_results` | integer \| null | Google's own estimate of how many results there are. |
| `organic` | SerpResult[] | Organic results, in page order (usually up to 10). |
| `ads` | SerpAd[] | Paid results on the page; empty when Google shows none. |
| `ai_overview` | string \| null | The AI overview's text, where Google shows one with the page; null when it has none or loads it separately. |
| `related_questions` | string[] | "People also ask" questions. |
| `related_searches` | string[] | "Related searches" at the foot of the page. |
| `knowledge_panel` | KnowledgePanel \| null | The knowledge panel, when the query names an entity Google knows; null otherwise. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/facebook/get/answer" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.facebook.com/fb-answers/peugeot-u1108-error-code/'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/get/answer",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.facebook.com/fb-answers/peugeot-u1108-error-code/"},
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
const url = new URL('https://api.okdata.online/v1/facebook/get/answer');
url.searchParams.set('url', "https://www.facebook.com/fb-answers/peugeot-u1108-error-code/");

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
    "capability": "facebook.get.answer",
    "url": "https://www.facebook.com/fb-answers/peugeot-u1108-error-code/"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Facebook Answers page and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "query": "best running shoes",
      "page": 1,
      "total_results": 115,
      "organic": [
        {
          "rank": 1,
          "title": "The 7 Best Running Shoes of 2026, Tested",
          "url": "https://www.example.com/best-running-shoes",
          "displayed_url": "https://www.example.com › guides",
          "source": "Example Running",
          "snippet": "We ran 400 miles in 30 pairs to find the best daily trainers, racers and stability shoes.",
          "date": null
        }
      ],
      "ads": [
        {
          "rank": 1,
          "position": "top",
          "title": "Compare Running Shoes | Free Returns",
          "url": "https://www.example-shop.com/running",
          "displayed_url": "www.example-shop.com/running",
          "snippet": "Shop 200+ running shoes from top brands. Free shipping over $50."
        }
      ],
      "ai_overview": "The best running shoe depends on your stride, terrain and workouts.",
      "related_questions": [
        "What are the best types of shoes to run in?"
      ],
      "related_searches": [
        "best running shoes for men"
      ],
      "knowledge_panel": {
        "title": "Tesla, Inc.",
        "type": "Automotive company",
        "description": "Tesla, Inc. is an American multinational automotive and clean energy company.",
        "website": "https://www.tesla.com",
        "image_url": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.get.answer",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### How much does the Facebook Answers page API cost?

One call costs $0.005 and returns one serp. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Facebook account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Facebook; nothing is fetched with your own Facebook account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Facebook does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Facebook endpoints

- [Facebook post search](https://okdata.online/apis/facebook/posts/search/): $0.075 per call · about 10 posts per page
- [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/): $0.075 per call
- [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/): $0.075 per call · about 3 posts per page
- [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/): $0.075 per call · about 10 comments per page
- [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/): $0.005 per call
- [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/): $0.005 per call · about 5 posts per page
- [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/): $0.005 per call · about 10 posts per page
- [Facebook post detail](https://okdata.online/apis/facebook/posts/get/): $0.005 per call
- [Facebook Page search](https://okdata.online/apis/facebook/pages/search/): $0.0035 per call · about 10 accounts per page
- [Facebook Marketplace search](https://okdata.online/apis/facebook/marketplace/items/search/): $0.0035 per call · about 20 products per page
- [Facebook Marketplace listing](https://okdata.online/apis/facebook/marketplace/items/get/): $0.0025 per call
- [Facebook event](https://okdata.online/apis/facebook/events/get/): $0.0025 per call
- [Facebook event search](https://okdata.online/apis/facebook/events/search/): $0.0025 per call · about 10 results per page
- [Facebook Page events](https://okdata.online/apis/facebook/pages/events/list/): $0.0025 per call · about 8 results per page
- [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Facebook page videos](https://okdata.online/apis/facebook/pages/videos/list/): $0.005 per call · about 10 videos per page
