# Discord server directory API

> Servers in Discord's public server directory (Discover), the most members first, 20 a page, in all categories or in gaming, entertainment, education, music or science and tech: name, invite link, description, members, icon, and in ext the members online, boosts, language, categories and keywords. discord.get.server takes the invite link.

Canonical page: https://okdata.online/apis/discord/servers/directory/list/

- **Endpoint**: `GET /v1/discord/list/directory_servers`
- **ID**: `discord.list.directory_servers`
- **Price**: $0.0035 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Community objects)
- **Status**: preview
- **Good for**: Creator discovery, Trend research

## Price

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: all / gaming / entertainment / education / music / science-and-tech | no | `all` | All categories (the default), or one: gaming, entertainment, education, music, science-and-tech. |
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
curl "https://api.okdata.online/v1/discord/list/directory_servers" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/discord/list/directory_servers",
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
const url = new URL('https://api.okdata.online/v1/discord/list/directory_servers');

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
    "capability": "discord.list.directory_servers"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Discord server directory and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "662267976984297473",
        "name": "Midjourney",
        "url": "https://discord.gg/midjourney",
        "description": "The official server for Midjourney, a text-to-image AI where your imagination is the only limit.",
        "avatar_url": "https://cdn.discordapp.com/icons/662267976984297473/39128f6c9fc33f4c95a27d4c601ad7db.png",
        "nsfw": false,
        "created_at": "2020-01-02T12:16:30.057Z",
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
    "capability": "discord.list.directory_servers",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the Discord server directory API cost?

One call costs $0.0035 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.175 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Discord account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Discord; nothing is fetched with your own Discord account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Discord does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Discord endpoints

- [Discord server profile](https://okdata.online/apis/discord/servers/get/): $0.0025 per call
- [Discord server widget](https://okdata.online/apis/discord/servers/widget/get/): $0.007 per call
