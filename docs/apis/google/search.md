# Google web search API

> A Google results page for a query, as a searcher in that country sees it: organic results (title, link, snippet, rank), ads, the AI overview, People also ask, related searches and the knowledge panel. One page of about 10 results a call; ask for page 2 and on with page. At busy times an answer may hold the organic results only; meta.unavailable then names the parts left out.

Canonical page: https://okdata.online/apis/google/search/

- **Endpoint**: `GET /v1/google/search`
- **ID**: `google.search`
- **Price**: $0.012 per call
- **Returns**: one Serp object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.012 and returns one serp. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `best running shoes`) |
| `country` | string | no |  | Country to search from, as a two-letter code (us, gb, de, jp…); results are localised to it. Google's default when left out. (e.g. `us`) |
| `language` | string | no |  | Interface language, as a two-letter code (en, fr, zh-cn…). (e.g. `en`) |
| `location` | string | no |  | A place to search from, by name, for local results (city, region, country). (e.g. `Austin, Texas, United States`) |
| `page` | integer | no | `1` | Results page, from 1 (1 to 10). (e.g. `1`) |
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
curl -G "https://api.okdata.online/v1/google/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=best running shoes'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "best running shoes"},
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
const url = new URL('https://api.okdata.online/v1/google/search');
url.searchParams.set('query', "best running shoes");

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
    "capability": "google.search",
    "query": "best running shoes"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google web search and sum up what comes back.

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
    "capability": "google.search",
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

### How much does the Google web search API cost?

One call costs $0.012 and returns one serp. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Google account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Google; nothing is fetched with your own Google account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Google does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Google endpoints

- [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/): $0.005 per call · about 10 advertisers per page
- [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/): $0.005 per call · about 40 ads per page
- [Google News search](https://okdata.online/apis/google/news/search/): $0.007 per call · about 100 results per page
- [Google Images search](https://okdata.online/apis/google/images/search/): $0.012 per call · about 20 results per page
- [Google Shopping search](https://okdata.online/apis/google/shopping/search/): $0.012 per call · about 40 products per page
- [Google Maps place search](https://okdata.online/apis/google/maps/places/search/): $0.007 per call · about 20 results per page
- [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/): $0.012 per call · about 100 board entries per page
- [Google search suggestions](https://okdata.online/apis/google/suggestions/list/): $0.012 per call · about 15 board entries per page
- [Google Videos search](https://okdata.online/apis/google/videos/search/): $0.012 per call
- [Google Scholar search](https://okdata.online/apis/google/scholar/search/): $0.012 per call
- [Google Patents search](https://okdata.online/apis/google/patents/search/): $0.012 per call
- [Google Jobs search](https://okdata.online/apis/google/jobs/search/): $0.012 per call · about 10 results per page
- [Google Maps place detail](https://okdata.online/apis/google/maps/places/get/): $0.0035 per call
- [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Google ad detail](https://okdata.online/apis/google/ads/get/): $0.005 per call
- [Google removed ads](https://okdata.online/apis/google/ads/removed/list/): $0.19 per call · about 100 ads per page
- [Google removed ad detail](https://okdata.online/apis/google/ads/removed/get/): $0.035 per call
- [Google election ads](https://okdata.online/apis/google/ads/political/list/): $0.016 per call · about 100 ads per page
- [Google top election advertisers](https://okdata.online/apis/google/advertisers/political/list/): $0.012 per call · about 100 advertisers per page
- [Google advertiser profile](https://okdata.online/apis/google/advertisers/get/): $0.0035 per call
- [Google Trends interest over time](https://okdata.online/apis/google/trends/interest/history/): $0.022 per call · about 5 results per page
- [Google News top stories](https://okdata.online/apis/google/news/headlines/list/): $0.016 per call · about 20 results per page
- [Google News topics](https://okdata.online/apis/google/news/topics/list/): $0.007 per call · about 10 results per page
- [Google News by topic](https://okdata.online/apis/google/news/topic_articles/list/): $0.016 per call · about 20 results per page
- [Google News local news](https://okdata.online/apis/google/news/local/list/): $0.035 per call · about 20 results per page
- [A publisher's news on Google News](https://okdata.online/apis/google/news/publisher/list/): $0.016 per call · about 20 results per page
- [Google News story coverage](https://okdata.online/apis/google/news/story/list/): $0.016 per call · about 20 results per page
- [Google News breaking news](https://okdata.online/apis/google/news/breaking/list/): $0.016 per call · about 20 results per page
- [Google News about a person, company or place](https://okdata.online/apis/google/news/entity/list/): $0.016 per call · about 20 results per page
- [Google News topic sections](https://okdata.online/apis/google/news/topic_sections/list/): $0.007 per call · about 10 results per page
- [Google News section](https://okdata.online/apis/google/news/section/list/): $0.016 per call · about 20 results per page
- [Google News editions](https://okdata.online/apis/google/news/editions/list/): $0.007 per call · about 50 results per page
- [Google Maps search suggestions](https://okdata.online/apis/google/maps/suggestions/list/): $0.0025 per call · about 5 board entries per page
- [Google Lens search by image](https://okdata.online/apis/google/images/search_by_image/): $0.007 per call · about 60 results per page
- [Google Trends interest by region](https://okdata.online/apis/google/trends/interest/regions/list/): $0.007 per call · about 50 results per page
