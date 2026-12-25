# Google AI Overview for a search API

> The AI Overview Google shows above the results for a search, read fresh from the country and in the interface language you choose: the whole overview in ai_overview (Markdown) and the sites it links to in organic (title, link and site); ext has the country and when it was read. Google shows an overview on some searches only: none for this one is not_found. For checking whether and how Google's AI answer mentions a brand or product (GEO). An answer takes about 1 to 2 minutes. If the answer is not ready in time, the same call made again within 15 minutes picks it up instead of asking anew.

Canonical page: https://okdata.online/apis/ai_search/google_ai_overview/answers/get/

- **Endpoint**: `GET /v1/ai_search/get/google_ai_overview`
- **ID**: `ai_search.get.google_ai_overview`
- **Price**: $0.0025 per call
- **Returns**: one Serp object (`data.item`)
- **Status**: preview
- **Good for**: AI search visibility

## Price

One call costs $0.0025 and returns one serp. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | The search, as a person would type it into Google (up to 2,000 characters). (e.g. `best running shoes for beginners`) |
| `country` | string | no |  | The country to ask from, as a two-letter code (us, gb, de, jp, br…; 40 countries); us when left out. Google shows different overviews by country. (e.g. `us`) |
| `language` | string | no |  | Google's interface language: en (the default), zh-cn, zh-tw, ja, ko, es, fr, de, it, pt, pt-br, nl, pl, ru, tr, ar, id, th, vi or hi. Use zh-cn for a Chinese search. (e.g. `en`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/ai_search/get/google_ai_overview" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=best running shoes for beginners'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ai_search/get/google_ai_overview",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "best running shoes for beginners"},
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
const url = new URL('https://api.okdata.online/v1/ai_search/get/google_ai_overview');
url.searchParams.set('query', "best running shoes for beginners");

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
    "capability": "ai_search.get.google_ai_overview",
    "query": "best running shoes for beginners"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google AI Overview for a search and sum up what comes back.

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
    "capability": "ai_search.get.google_ai_overview",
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

### How much does the Google AI Overview for a search API cost?

One call costs $0.0025 and returns one serp. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a AI search account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from AI search; nothing is fetched with your own AI search account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if AI search does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More AI search endpoints

- [Doubao answer](https://okdata.online/apis/ai_search/doubao/answers/get/): $0.028 per call
- [DeepSeek answer](https://okdata.online/apis/ai_search/deepseek/answers/get/): $0.035 per call
- [Kimi answer](https://okdata.online/apis/ai_search/kimi/answers/get/): $0.028 per call
- [Yuanbao answer](https://okdata.online/apis/ai_search/yuanbao/answers/get/): $0.028 per call
- [Qwen answer](https://okdata.online/apis/ai_search/qwen/answers/get/): $0.028 per call
- [Qwen product recommendations](https://okdata.online/apis/ai_search/qwen/products/list/): $0.06 per call
- [Doubao product recommendations](https://okdata.online/apis/ai_search/doubao/products/list/): $0.06 per call
- [Baidu AI answer](https://okdata.online/apis/ai_search/baidu/answers/get/): $0.028 per call
- [ChatGPT answer](https://okdata.online/apis/ai_search/chatgpt/answers/get/): $0.0025 per call
- [Gemini answer](https://okdata.online/apis/ai_search/gemini/answers/get/): $0.0025 per call
- [Perplexity answer](https://okdata.online/apis/ai_search/perplexity/answers/get/): $0.0025 per call
- [Microsoft Copilot answer](https://okdata.online/apis/ai_search/copilot/answers/get/): $0.0025 per call
- [Google AI Mode answer](https://okdata.online/apis/ai_search/google_ai_mode/answers/get/): $0.0025 per call
