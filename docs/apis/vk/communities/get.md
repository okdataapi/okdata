# VK community profile API

> One public VK community (a brand, media or group page): name, description, subscribers, avatar and cover image.

Canonical page: https://okdata.online/apis/vk/communities/get/

- **Endpoint**: `GET /v1/vk/get/community`
- **ID**: `vk.get.community`
- **Price**: $0.0025 per call
- **Returns**: one Community object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0025 and returns one community. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | A public VK community: its number, as in vk.com/club22822305 (club… and public… forms work too), or that link. Short names such as vk.com/durov cannot be looked up. (e.g. `22822305`) |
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
curl -G "https://api.okdata.online/v1/vk/get/community" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=22822305'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/vk/get/community",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "22822305"},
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
const url = new URL('https://api.okdata.online/v1/vk/get/community');
url.searchParams.set('id', "22822305");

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
    "capability": "vk.get.community",
    "id": "22822305"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use VK community profile and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "22822305",
      "name": "ВКонтакте",
      "url": "https://vk.com/club22822305",
      "description": "Социальная сеть",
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
    "capability": "vk.get.community",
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

### How much does the VK community profile API cost?

One call costs $0.0025 and returns one community. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a VK (VKontakte) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from VK (VKontakte); nothing is fetched with your own VK (VKontakte) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if VK (VKontakte) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More VK (VKontakte) endpoints

- [VK community posts](https://okdata.online/apis/vk/communities/posts/list/): $0.028 per call · about 10 posts per page
- [VK video search](https://okdata.online/apis/vk/videos/search/): $0.035 per call · about 10 videos per page
