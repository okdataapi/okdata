# Instagram hashtag search API

> Instagram hashtags matching a keyword, up to 55 in rank order: name, link and post count. Use the name with instagram.hashtags.posts.list for its posts.

Canonical page: https://okdata.online/apis/instagram/hashtags/search/

- **Endpoint**: `GET /v1/instagram/hashtags/search`
- **ID**: `instagram.hashtags.search`
- **Price**: $0.005 per call · about 55 results per page
- **Returns**: a page of about 55 results (`data.items`, Topic objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.005 and returns one page of about 55 results. Collecting 1,000 results takes about 19 calls, $0.095 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `skincare`) |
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
curl -G "https://api.okdata.online/v1/instagram/hashtags/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=skincare'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/instagram/hashtags/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "skincare"},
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
const url = new URL('https://api.okdata.online/v1/instagram/hashtags/search');
url.searchParams.set('query', "skincare");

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
    "capability": "instagram.hashtags.search",
    "query": "skincare"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Instagram hashtag search and sum up what comes back.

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
    "capability": "instagram.hashtags.search",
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

### How much does the Instagram hashtag search API cost?

One call costs $0.005 and returns one page of about 55 results. Collecting 1,000 results takes about 19 calls, $0.095 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a Instagram account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Instagram; nothing is fetched with your own Instagram account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Instagram does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Instagram endpoints

- [Instagram account profile](https://okdata.online/apis/instagram/users/get/): $0.005 per call
- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/): $0.005 per call · about 12 posts per page
- [Instagram post detail](https://okdata.online/apis/instagram/posts/get/): $0.005 per call
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/): $0.005 per call · about 15 comments per page
- [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/): $0.005 per call · about 15 comments per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/): $0.005 per call · about 10 posts per page
- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/): $0.005 per call
- [Instagram account search](https://okdata.online/apis/instagram/users/search/): $0.0025 per call · about 20 accounts per page
- [Instagram post and reel files](https://okdata.online/apis/instagram/posts/media/get/): $0.005 per call
- [Instagram Reels search](https://okdata.online/apis/instagram/reels/search/): $0.022 per call · about 20 posts per page
- [Instagram posts at a place](https://okdata.online/apis/instagram/locations/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram place detail](https://okdata.online/apis/instagram/locations/get/): $0.0025 per call
- [Instagram related accounts](https://okdata.online/apis/instagram/users/related/): $0.005 per call · about 80 accounts per page
- [Instagram account stories](https://okdata.online/apis/instagram/users/stories/list/): $0.005 per call · about 10 posts per page
- [Instagram posts tagging an account](https://okdata.online/apis/instagram/users/tagged_posts/list/): $0.005 per call · about 20 posts per page
- [Instagram Reels using a track](https://okdata.online/apis/instagram/music/reels/list/): $0.0025 per call · about 12 posts per page
- [Instagram recommended Reels](https://okdata.online/apis/instagram/reels/recommended/list/): $0.0025 per call · about 10 posts per page
- [Instagram account reposts](https://okdata.online/apis/instagram/users/reposts/list/): $0.0025 per call · about 12 posts per page
- [Instagram story highlights](https://okdata.online/apis/instagram/users/highlights/list/): $0.0035 per call · about 10 results per page
- [Instagram stories in a highlight](https://okdata.online/apis/instagram/highlights/stories/list/): $0.0025 per call · about 10 posts per page
- [Instagram cities in a country](https://okdata.online/apis/instagram/cities/list/): $0.0025 per call · about 96 results per page
- [Instagram places in a city](https://okdata.online/apis/instagram/cities/locations/list/): $0.0025 per call · about 96 results per page
- [Instagram places nearby](https://okdata.online/apis/instagram/locations/related/): $0.0025 per call · about 20 results per page
- [Instagram place search](https://okdata.online/apis/instagram/locations/search/): $0.005 per call · about 30 results per page
- [Instagram music search](https://okdata.online/apis/instagram/music/search/): $0.005 per call · about 10 results per page
- [Instagram Explore posts](https://okdata.online/apis/instagram/explore/posts/list/): $0.0025 per call · about 12 posts per page
- [Instagram account engagement](https://okdata.online/apis/instagram/users/metrics/): $0.0025 per call
- [Instagram post search](https://okdata.online/apis/instagram/posts/search/): $0.022 per call · about 20 posts per page
