# Odysee channel search API

> Odysee channels whose name or description matches the words, 20 a page: the channel's @name (what odysee.list.channel_videos takes), title, description, avatar, followers, when it was created (ext.created_at) and link.

Canonical page: https://okdata.online/apis/odysee/channels/search/

- **Endpoint**: `GET /v1/odysee/search/channels`
- **ID**: `odysee.search.channels`
- **Price**: $0.028 per call · about 20 accounts per page
- **Returns**: a page of about 20 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.028 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `linux`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Account](https://okdata.online/docs/objects/account/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/odysee/search/channels" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=linux'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/odysee/search/channels",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "linux"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/odysee/search/channels');
url.searchParams.set('query', "linux");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "odysee.search.channels",
    "query": "linux"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Odysee channel search and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3fda836a92faaceedfe398225fb9b2ee2ed1f01a",
        "url": "https://odysee.com/@lbry:3fda836a92faaceedfe398225fb9b2ee2ed1f01a",
        "username": "@lbry",
        "name": "LBRY",
        "bio": "Videos about the LBRY protocol and Odysee.",
        "avatar_url": null,
        "verified": null,
        "followers": 18240,
        "following": null,
        "posts": null,
        "likes": null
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
    "capability": "odysee.search.channels",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### How much does the Odysee channel search API cost?

One call costs $0.028 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Odysee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Odysee; nothing is fetched with your own Odysee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Odysee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Odysee endpoints

- [Odysee videos by tag](https://okdata.online/apis/odysee/tags/videos/list/): $0.0035 per call · about 20 videos per page
- [Odysee video search](https://okdata.online/apis/odysee/videos/search/): $0.0035 per call · about 20 videos per page
- [Odysee trending videos](https://okdata.online/apis/odysee/videos/trending/): $0.0035 per call · about 20 videos per page
- [An Odysee channel's videos](https://okdata.online/apis/odysee/channels/videos/list/): $0.075 per call · about 20 videos per page
- [Odysee videos by category](https://okdata.online/apis/odysee/categories/videos/list/): $0.028 per call · about 20 videos per page
- [Odysee live now](https://okdata.online/apis/odysee/streams/trending/): $0.028 per call · about 20 results per page
- [Odysee related videos](https://okdata.online/apis/odysee/videos/related/): $0.045 per call · about 30 videos per page
- [Odysee video details](https://okdata.online/apis/odysee/videos/get/): $0.0025 per call
