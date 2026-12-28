# Threads search suggestions API

> The searches the Threads search box suggests as someone types, in its order, each with its Threads search link. Words only: the accounts it also suggests are not given.

Canonical page: https://okdata.online/apis/threads/suggestions/list/

- **Endpoint**: `GET /v1/threads/list/search_suggestions`
- **ID**: `threads.list.search_suggestions`
- **Price**: $0.0025 per call · about 10 board entries per page
- **Returns**: a page of about 10 board entries (`data.items`, Trend objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.0025 and returns one page of about 10 board entries. Collecting 1,000 board entries takes about 100 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | What someone has typed so far, up to 50 characters. (e.g. `coffee`) |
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
curl -G "https://api.okdata.online/v1/threads/list/search_suggestions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=coffee'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/threads/list/search_suggestions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "coffee"},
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
const url = new URL('https://api.okdata.online/v1/threads/list/search_suggestions');
url.searchParams.set('query', "coffee");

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
    "capability": "threads.list.search_suggestions",
    "query": "coffee"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Threads search suggestions and show me the top ten right now.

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
        "platform": "threads"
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
    "capability": "threads.list.search_suggestions",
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

### How much does the Threads search suggestions API cost?

One call costs $0.0025 and returns one page of about 10 board entries. Collecting 1,000 board entries takes about 100 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Threads account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Threads; nothing is fetched with your own Threads account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Threads does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Threads endpoints

- [Threads post search](https://okdata.online/apis/threads/posts/search/): $0.005 per call · about 20 posts per page
- [Threads post detail](https://okdata.online/apis/threads/posts/get/): $0.005 per call
- [Threads account posts](https://okdata.online/apis/threads/users/posts/list/): $0.005 per call · about 25 posts per page
- [Threads post replies](https://okdata.online/apis/threads/posts/comments/list/): $0.005 per call · about 20 comments per page
- [Threads profile](https://okdata.online/apis/threads/users/get/): $0.005 per call
- [Threads account search](https://okdata.online/apis/threads/users/search/): $0.005 per call · about 20 accounts per page
- [Threads trending now](https://okdata.online/apis/threads/trends/list/): $0.0025 per call · about 15 board entries per page
- [Threads topic posts](https://okdata.online/apis/threads/topics/posts/list/): $0.0025 per call · about 10 posts per page
- [Threads account engagement](https://okdata.online/apis/threads/users/metrics/): $0.0025 per call
- [Threads communities](https://okdata.online/apis/threads/communities/list/): $0.0025 per call · about 20 accounts per page
- [Threads recommended posts](https://okdata.online/apis/threads/posts/recommended/list/): $0.0025 per call · about 10 posts per page
- [Threads account reposts](https://okdata.online/apis/threads/users/reposts/list/): $0.0025 per call · about 10 posts per page
- [Threads account replies](https://okdata.online/apis/threads/users/replies/list/): $0.0025 per call · about 10 posts per page
- [Threads account media posts](https://okdata.online/apis/threads/users/media/list/): $0.0025 per call · about 10 posts per page
- [Threads thread](https://okdata.online/apis/threads/threads/posts/list/): $0.0025 per call · about 20 posts per page
