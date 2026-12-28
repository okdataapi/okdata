# Google Trends trending now API

> What a country is searching for right now, from Google Trends' Trending now: each search, its search volume and a link, by rank, over the past 4, 24 or 48 hours or 7 days. 100 by default, up to 1,000.

Canonical page: https://okdata.online/apis/google/trends/trending/list/

- **Endpoint**: `GET /v1/google/trends/trending/list`
- **ID**: `google.trends.trending.list`
- **Price**: $0.012 per call · about 100 board entries per page
- **Returns**: a page of about 100 board entries (`data.items`, Trend objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.012 and returns one page of about 100 board entries. Collecting 1,000 board entries takes about 10 calls, $0.12 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `country` | string | yes |  | Where, as a two-letter country code (US, GB, JP…), or a region code such as US-CA. (e.g. `US`) |
| `hours` | string: 4 / 24 / 48 / 168 | no | `4` | Over the past 4, 24 (the default), 48 hours, or 168 (7 days). |
| `language` | string | no |  | Interface language, as a two-letter code (en, fr, zh-cn…). (e.g. `en`) |
| `limit` | integer | no | `100` | How many, from the top (1 to 1,000; 100 by default). (e.g. `100`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Trend](https://okdata.online/docs/objects/trend/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Position on the board, 1 is the top. |
| `name` | string | The topic or search term. |
| `heat` | number \| null | The heat score the platform shows; scales differ by platform. |
| `url` | string \| null | Link to the topic page, if there is one. |
| `platform` | string | The platform whose list the entry is on, e.g. weibo: what tells entries apart on all.trends.list. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/google/trends/trending/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'country=US'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google/trends/trending/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"country": "US"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["heat"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/google/trends/trending/list');
url.searchParams.set('country', "US");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.heat);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "google.trends.trending.list",
    "country": "US"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google Trends trending now and show me the top ten right now.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "first snow",
        "heat": 4821000,
        "url": "https://example.com/trend/first-snow",
        "platform": "google"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "google.trends.trending.list",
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

### How much does the Google Trends trending now API cost?

One call costs $0.012 and returns one page of about 100 board entries. Collecting 1,000 board entries takes about 10 calls, $0.12 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a Google account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Google; nothing is fetched with your own Google account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Google does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Google endpoints

- [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/): $0.005 per call · about 10 advertisers per page
- [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/): $0.005 per call · about 40 ads per page
- [Google web search](https://okdata.online/apis/google/search/): $0.012 per call
- [Google News search](https://okdata.online/apis/google/news/search/): $0.007 per call · about 100 results per page
- [Google Images search](https://okdata.online/apis/google/images/search/): $0.012 per call · about 20 results per page
- [Google Shopping search](https://okdata.online/apis/google/shopping/search/): $0.012 per call · about 40 products per page
- [Google Maps place search](https://okdata.online/apis/google/maps/places/search/): $0.007 per call · about 20 results per page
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
