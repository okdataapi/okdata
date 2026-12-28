# Lemon8 topic API

> One Lemon8 topic by its ID: name, description, link, total views and followers (in ext).

Canonical page: https://okdata.online/apis/lemon8/topics/get/

- **Endpoint**: `GET /v1/lemon8/topics/get`
- **ID**: `lemon8.topics.get`
- **Price**: $0.0025 per call
- **Returns**: one Topic object (`data.item`)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0025 and returns one topic. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The topic ID (digits), from a lemon8-app.com/topic/<id> link. (e.g. `7174447913778593798`) |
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
curl -G "https://api.okdata.online/v1/lemon8/topics/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7174447913778593798'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/lemon8/topics/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7174447913778593798"},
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
const url = new URL('https://api.okdata.online/v1/lemon8/topics/get');
url.searchParams.set('id', "7174447913778593798");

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
    "capability": "lemon8.topics.get",
    "id": "7174447913778593798"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Lemon8 topic and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": null,
      "name": null,
      "url": null,
      "description": null,
      "metrics": {
        "views": null,
        "posts": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "lemon8.topics.get",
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

### How much does the Lemon8 topic API cost?

One call costs $0.0025 and returns one topic. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Lemon8 account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Lemon8; nothing is fetched with your own Lemon8 account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Lemon8 does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Lemon8 endpoints

- [Lemon8 post search](https://okdata.online/apis/lemon8/posts/search/): $0.0025 per call · about 8 posts per page
- [Lemon8 post detail](https://okdata.online/apis/lemon8/posts/get/): $0.0025 per call
- [Lemon8 post comments](https://okdata.online/apis/lemon8/posts/comments/list/): $0.005 per call · about 20 comments per page
- [Lemon8 hot searches](https://okdata.online/apis/lemon8/trends/list/): $0.0025 per call · about 10 board entries per page
- [Lemon8 account](https://okdata.online/apis/lemon8/users/get/): $0.0025 per call
