# Zhihu AI answer API

> Zhihu's AI answer (知乎直答) to a question or keyword: the written answer in Markdown (ai_overview), drawn from Zhihu and the web; the sources it cites, when it cites any (organic, with titles, links and snippets; [n] in the answer is organic result n); and the follow-up questions it suggests (related_searches).

Canonical page: https://okdata.online/apis/zhihu/ai_answers/get/

- **Endpoint**: `GET /v1/zhihu/get/ai_answer`
- **ID**: `zhihu.get.ai_answer`
- **Price**: $0.012 per call
- **Returns**: one Serp object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.012 and returns one serp. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `如何开始学习 Python`) |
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
curl -G "https://api.okdata.online/v1/zhihu/get/ai_answer" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=如何开始学习 Python'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/get/ai_answer",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "如何开始学习 Python"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/get/ai_answer');
url.searchParams.set('query', "如何开始学习 Python");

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
    "capability": "zhihu.get.ai_answer",
    "query": "如何开始学习 Python"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhihu AI answer and sum up what comes back.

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
    "capability": "zhihu.get.ai_answer",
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

### How much does the Zhihu AI answer API cost?

One call costs $0.012 and returns one serp. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Zhihu account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhihu; nothing is fetched with your own Zhihu account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhihu does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhihu endpoints

- [Zhihu search](https://okdata.online/apis/zhihu/posts/search/): $0.0025 per call · about 20 posts per page
- [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu question detail](https://okdata.online/apis/zhihu/questions/get/): $0.0025 per call
- [Zhihu related questions](https://okdata.online/apis/zhihu/questions/related/list/): $0.0025 per call · about 5 posts per page
- [Zhihu answer detail](https://okdata.online/apis/zhihu/answers/get/): $0.0025 per call
- [Zhihu answer comments](https://okdata.online/apis/zhihu/answers/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu comment replies](https://okdata.online/apis/zhihu/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Zhihu article detail](https://okdata.online/apis/zhihu/articles/get/): $0.0025 per call
- [Zhihu column articles](https://okdata.online/apis/zhihu/columns/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu pin detail](https://okdata.online/apis/zhihu/pins/get/): $0.0025 per call
- [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/): $0.0025 per call · about 30 board entries per page
- [Zhihu user profile](https://okdata.online/apis/zhihu/users/get/): $0.0025 per call
- [Zhihu user search](https://okdata.online/apis/zhihu/users/search/): $0.0025 per call · about 20 accounts per page
- [Zhihu user answers](https://okdata.online/apis/zhihu/users/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu user articles](https://okdata.online/apis/zhihu/users/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu user pins](https://okdata.online/apis/zhihu/users/pins/list/): $0.0025 per call · about 20 posts per page
- [Zhihu topic search](https://okdata.online/apis/zhihu/topics/search/): $0.0025 per call · about 20 results per page
- [Zhihu search suggestions](https://okdata.online/apis/zhihu/keywords/related/): $0.022 per call · about 10 results per page
- [Zhihu user questions](https://okdata.online/apis/zhihu/users/questions/list/): $0.06 per call · about 20 posts per page
- [Zhihu user columns](https://okdata.online/apis/zhihu/users/columns/list/): $0.06 per call · about 20 results per page
- [Zhihu user collections](https://okdata.online/apis/zhihu/users/collections/list/): $0.06 per call · about 20 results per page
- [Zhihu collection items](https://okdata.online/apis/zhihu/collections/items/list/): $0.06 per call · about 20 posts per page
- [Zhihu column search](https://okdata.online/apis/zhihu/columns/search/): $0.0025 per call · about 20 results per page
- [Zhihu pin comments](https://okdata.online/apis/zhihu/pins/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu question comments](https://okdata.online/apis/zhihu/questions/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu article comments](https://okdata.online/apis/zhihu/articles/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu video search](https://okdata.online/apis/zhihu/videos/search/): $0.0025 per call · about 20 videos per page
- [Zhihu paper search](https://okdata.online/apis/zhihu/papers/search/): $0.0025 per call · about 20 posts per page
- [Zhihu e-book search](https://okdata.online/apis/zhihu/ebooks/search/): $0.0025 per call · about 20 posts per page
- [Zhihu paid story search (盐选)](https://okdata.online/apis/zhihu/paid_stories/search/): $0.0025 per call · about 20 posts per page
- [Articles Zhihu recommends next to an article](https://okdata.online/apis/zhihu/articles/related/): $0.0025 per call · about 12 articles per page
- [Zhihu search discoveries](https://okdata.online/apis/zhihu/search_discoveries/list/): $0.0025 per call · about 12 board entries per page
- [A Zhihu account's included articles](https://okdata.online/apis/zhihu/users/included_articles/list/): $0.0025 per call · about 20 posts per page
- [Zhihu home feed](https://okdata.online/apis/zhihu/home/posts/list/): $0.0025 per call · about 6 posts per page
- [Zhihu hot searches with heat](https://okdata.online/apis/zhihu/hot_searches/list/): $0.022 per call · about 30 board entries per page
