# X community search API

> Communities matching keywords, about 20 a page: name, member count and whether X marks it NSFW; ext has its topic and banner. x.communities.get gives one community in full, x.communities.posts.list its posts.

Canonical page: https://okdata.online/apis/x/communities/search/

- **Endpoint**: `GET /v1/x/search/communities`
- **ID**: `x.search.communities`
- **Price**: $0.0025 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Community objects)
- **Status**: preview
- **Good for**: Content research, Creator discovery

## Price

One call costs $0.0025 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `ai`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Community](https://okdata.online/docs/objects/community/).

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the community. |
| `url` | string \| null | Link to the community. |
| `description` | string \| null | What the community says it is about. |
| `avatar_url` | string \| null | Icon of the community. |
| `nsfw` | boolean \| null | Whether it is marked as adult content. |
| `created_at` | string \| null | When the community was created. |
| `metrics` | CommunityMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/x/search/communities" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=ai'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/x/search/communities",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "ai"},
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
const url = new URL('https://api.okdata.online/v1/x/search/communities');
url.searchParams.set('query', "ai");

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
    "capability": "x.search.communities",
    "query": "ai"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use X community search and sum up what comes back.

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
        "avatar_url": null,
        "nsfw": null,
        "created_at": null,
        "metrics": {
          "members": null
        }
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
    "capability": "x.search.communities",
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

### How much does the X community search API cost?

One call costs $0.0025 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a X (Twitter) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from X (Twitter); nothing is fetched with your own X (Twitter) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if X (Twitter) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More X (Twitter) endpoints

- [X post detail](https://okdata.online/apis/x/posts/get/): $0.0025 per call
- [X post search](https://okdata.online/apis/x/posts/search/): $0.006 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/): $0.0025 per account · at most $0.25 per call
- [X account posts](https://okdata.online/apis/x/users/posts/list/): $0.0025 per call · about 20 posts per page
- [X post replies](https://okdata.online/apis/x/posts/replies/list/): $0.0035 per call · about 35 posts per page
- [X post quotes](https://okdata.online/apis/x/posts/quotes/list/): $0.00033 per post · at most $0.0066 per call
- [X article](https://okdata.online/apis/x/posts/article/get/): $0.0025 per call
- [X thread](https://okdata.online/apis/x/threads/posts/list/): $0.005 per call · about 100 posts per page
- [X account search](https://okdata.online/apis/x/users/search/): $0.00044 per account · at most $0.0088 per call
- [X account mentions](https://okdata.online/apis/x/users/mentions/list/): $0.00033 per post · at most $0.0066 per call
- [X list posts](https://okdata.online/apis/x/lists/posts/list/): $0.0035 per call · about 100 posts per page
- [X community profile](https://okdata.online/apis/x/communities/get/): $0.0025 per call
- [X community posts](https://okdata.online/apis/x/communities/posts/list/): $0.00033 per post · at most $0.0066 per call
- [X account reposts](https://okdata.online/apis/x/users/reposts/list/): $0.0025 per call · about 20 posts per page
- [X account live status](https://okdata.online/apis/x/live/users/get/): $0.0025 per call
- [X video transcript](https://okdata.online/apis/x/posts/transcript/get/): $0.06 per call
- [X account media posts](https://okdata.online/apis/x/users/media/list/): $0.0035 per call · about 20 posts per page
- [X account replies](https://okdata.online/apis/x/users/replies/list/): $0.0035 per call · about 20 posts per page
- [X list details](https://okdata.online/apis/x/lists/get/): $0.035 per call
- [X top accounts board](https://okdata.online/apis/x/users/trending/): $0.022 per call · about 20 accounts per page
- [X most viewed posts of the week](https://okdata.online/apis/x/posts/trending/): $0.0035 per call · about 20 posts per page
