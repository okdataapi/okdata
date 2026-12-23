# Douban group profile API

> One Douban group by its number or link: name, description, avatar, member count and when it was created; ext has the slogan, post count, what members are called and the group's tags.

Canonical page: https://okdata.online/apis/douban/groups/get/

- **Endpoint**: `GET /v1/douban/get/group`
- **ID**: `douban.get.group`
- **Price**: $0.0025 per call
- **Returns**: one Community object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.0025 and returns one community. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The group: its number (douban.com/group/<number>) or its link. (e.g. `692275`) |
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
curl -G "https://api.okdata.online/v1/douban/get/group" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=692275'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douban/get/group",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "692275"},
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
const url = new URL('https://api.okdata.online/v1/douban/get/group');
url.searchParams.set('id', "692275");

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
    "capability": "douban.get.group",
    "id": "692275"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douban group profile and sum up what comes back.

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
      "avatar_url": null,
      "nsfw": null,
      "created_at": null,
      "metrics": {
        "members": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douban.get.group",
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

### How much does the Douban group profile API cost?

One call costs $0.0025 and returns one community. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Douban Movie account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douban Movie; nothing is fetched with your own Douban Movie account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douban Movie does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douban Movie endpoints

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/): $0.035 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/): $0.035 per call · about 20 results per page
- [Douban title details](https://okdata.online/apis/douban/titles/get/): $0.035 per call
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/): $0.035 per call · about 20 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/): $0.035 per call
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/): $0.035 per call · about 20 reviews per page
- [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/): $0.016 per call · about 20 results per page
- [Douban group topics](https://okdata.online/apis/douban/groups/topics/list/): $0.06 per call · about 20 posts per page
- [Douban group topic](https://okdata.online/apis/douban/groups/topics/get/): $0.0035 per call
- [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/): $0.0035 per call · about 100 comments per page
