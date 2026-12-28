# Search posts across Chinese platforms API

> One keyword search over news and media sites (Toutiao, Xigua, Sohu, Baijiahao and more), Weibo, WeChat articles, Zhihu, Douyin, Xiaohongshu, Bilibili and Kuaishou (or just one of them) for a span of time, 10 posts a page, oldest first from the start of the span: link, title, text, pictures, time posted and the author's name; ext has the source as the results name it and, where there is one, the matching platform ID here. query takes A && B, A || B, -A, parentheses and "exact words". No likes or other counts; rare words can miss posts. Without since and until the span is the last 24 hours.

Canonical page: https://okdata.online/apis/all/posts/search/

- **Endpoint**: `GET /v1/all/search/posts`
- **ID**: `all.search.posts`
- **Price**: $0.06 per call · about 10 posts per page
- **Returns**: a page of about 10 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Word of mouth, Competitor monitoring, Trend research

## Price

One call costs $0.06 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `瑞幸 && 新品`) |
| `source` | string: all / news / weibo / wechat_mp / zhihu / douyin / xiaohongshu / bilibili / kuaishou | no | `all` | all (the default), or one of news, weibo, wechat_mp, zhihu, douyin, xiaohongshu, bilibili, kuaishou. |
| `since` | string | no |  | Start of the span, YYYY-MM-DD or YYYY-MM-DD HH:MM, Beijing time; 24 hours before until when left out. since and until may be at most 31 days apart. (e.g. `2026-12-24 08:00`) |
| `until` | string | no |  | End of the span, same format; now when left out. A bare date runs to its end. (e.g. `2026-12-25 08:00`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/all/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=瑞幸 && 新品'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/search/posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "瑞幸 && 新品"},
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
const url = new URL('https://api.okdata.online/v1/all/search/posts');
url.searchParams.set('query', "瑞幸 && 新品");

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
    "capability": "all.search.posts",
    "query": "瑞幸 && 新品"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Search posts across Chinese platforms and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7301234567890123456",
        "url": "https://example.com/post/7301234567890123456",
        "type": "video",
        "title": "Two nights, one backpack",
        "text": "Everything I packed for two nights in the hills.",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "MS4wLjABAAAAx7",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
          "comments": 1312,
          "shares": 2210,
          "favorites": 9650,
          "reposts": 640
        },
        "images": [
          "https://cdn.example.com/img/1.jpg"
        ],
        "hashtags": [
          "camping",
          "gear"
        ]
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
    "capability": "all.search.posts",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Search posts across Chinese platforms API cost?

One call costs $0.06 and returns one page of about 10 posts. Collecting 1,000 posts takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
