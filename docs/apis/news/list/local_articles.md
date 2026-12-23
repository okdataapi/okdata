# Chinese local news by region API

> A province's or city's latest local news from regional outlets, optionally matching a keyword: headline, source, publish time and link.

Canonical page: https://okdata.online/apis/news/list/local_articles/

- **Endpoint**: `GET /v1/news/list/local_articles`
- **ID**: `news.list.local_articles`
- **Price**: $0.005 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, NewsArticle objects)
- **Status**: preview
- **Good for**: Word of mouth, Content research

## Price

One call costs $0.005 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `region` | string | yes |  | Province or city in Chinese, without 省 or 市 (广东, 深圳). (e.g. `广东`) |
| `query` | string | no |  | Only news matching this keyword. (e.g. `科技`) |
| `page` | string | no |  | Page number, from 1. (e.g. `1`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [NewsArticle](https://okdata.online/docs/objects/news_article/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Place in the list, from 1. |
| `title` | string | Headline. |
| `url` | string | The article. |
| `source` | string \| null | The publication's name. |
| `authors` | string[] \| null | Bylines, where Google lists them. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC. |
| `thumbnail_url` | string \| null | Thumbnail. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/news/list/local_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'region=广东'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/news/list/local_articles",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"region": "广东"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/news/list/local_articles');
url.searchParams.set('region', "广东");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "news.list.local_articles",
    "region": "广东"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Chinese local news by region and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "Bipartisan desire to regulate AI faces obstacles in Congress",
        "url": "https://www.example-news.com/2026/11/26/ai-regulation.html",
        "source": "Example News",
        "authors": [
          "Jane Doe"
        ],
        "published_at": "2026-11-26T10:03:47Z",
        "thumbnail_url": "https://www.example-news.com/images/ai-regulation.jpg"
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
    "capability": "news.list.local_articles",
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

### How much does the Chinese local news by region API cost?

One call costs $0.005 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.50 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a Chinese news account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Chinese news; nothing is fetched with your own Chinese news account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Chinese news does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Chinese news endpoints

- [Chinese news by category](https://okdata.online/apis/news/list/articles/): $0.005 per call · about 20 results per page
- [Chinese news search](https://okdata.online/apis/news/search/articles/): $0.005 per call · about 20 results per page
- [Tencent hot searches](https://okdata.online/apis/news/tencent/trends/list/): $0.0025 per call · about 40 board entries per page
- [Daily news brief](https://okdata.online/apis/news/briefs/list/): $0.0025 per call · about 40 results per page
