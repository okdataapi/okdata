# Reddit Explore topics API

> The topics on Reddit's Explore page (Games, Technology, Sports and so on): name, link and the topic ID that reddit.topics.subreddits.list takes.

Canonical page: https://okdata.online/apis/reddit/topics/list/

- **Endpoint**: `GET /v1/reddit/list/topics`
- **ID**: `reddit.list.topics`
- **Price**: $0.0025 per call · about 26 results per page
- **Returns**: a page of about 26 results (`data.items`, Topic objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0025 and returns one page of about 26 results. Collecting 1,000 results takes about 39 calls, $0.0975 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Topic](https://okdata.online/docs/objects/topic/).

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the topic. |
| `url` | string \| null | Link to the topic page. |
| `description` | string \| null | What the topic page says it is about; null when it says nothing. |
| `metrics` | TopicMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/reddit/list/topics" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/reddit/list/topics",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/reddit/list/topics');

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
    "capability": "reddit.list.topics"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Reddit Explore topics and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": null,
        "name": null,
        "url": null,
        "description": null,
        "metrics": {
          "views": null,
          "posts": null
        }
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
    "capability": "reddit.list.topics",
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

### How much does the Reddit Explore topics API cost?

One call costs $0.0025 and returns one page of about 26 results. Collecting 1,000 results takes about 39 calls, $0.0975 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Reddit account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Reddit; nothing is fetched with your own Reddit account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Reddit does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Reddit endpoints

- [Reddit post search](https://okdata.online/apis/reddit/posts/search/): $0.005 per call · about 25 posts per page
- [Reddit post detail](https://okdata.online/apis/reddit/posts/get/): $0.0025 per call
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/): $0.0025 per call · about 10 comments per page
- [Reddit Popular feed](https://okdata.online/apis/reddit/popular/posts/list/): $0.0025 per call · about 10 posts per page
- [Reddit community posts](https://okdata.online/apis/reddit/subreddits/posts/list/): $0.005 per call · about 25 posts per page
- [Reddit community profile](https://okdata.online/apis/reddit/subreddits/get/): $0.0025 per call
- [Reddit trending searches](https://okdata.online/apis/reddit/trends/list/): $0.0025 per call · about 6 board entries per page
- [Reddit user profile](https://okdata.online/apis/reddit/users/get/): $0.0025 per call
- [Reddit user posts](https://okdata.online/apis/reddit/users/posts/list/): $0.0025 per call · about 25 posts per page
- [Reddit user active communities](https://okdata.online/apis/reddit/users/subreddits/list/): $0.0025 per call · about 30 accounts per page
- [Reddit video transcript](https://okdata.online/apis/reddit/posts/transcript/get/): $0.005 per call
- [Reddit search inside a community](https://okdata.online/apis/reddit/subreddits/posts/search/): $0.005 per call · about 10 posts per page
- [Reddit user comments](https://okdata.online/apis/reddit/users/comments/list/): $0.0025 per call · about 25 comments per page
- [Reddit comment replies](https://okdata.online/apis/reddit/comments/replies/list/): $0.0025 per call · about 10 comments per page
- [Reddit News and Games feeds](https://okdata.online/apis/reddit/feeds/posts/list/): $0.0025 per call · about 25 posts per page
- [Reddit community highlights](https://okdata.online/apis/reddit/subreddits/highlights/list/): $0.0025 per call · about 4 posts per page
- [Reddit communities in a topic](https://okdata.online/apis/reddit/topics/subreddits/list/): $0.0025 per call · about 100 accounts per page
- [Reddit search suggestions](https://okdata.online/apis/reddit/suggestions/list/): $0.0025 per call · about 5 board entries per page
