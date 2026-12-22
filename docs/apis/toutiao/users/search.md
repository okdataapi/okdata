# Toutiao account search API

> Find Toutiao accounts by keyword: the first 10, each with its user ID (the one toutiao.users.get takes), name, bio, avatar, followers and verification.

Canonical page: https://okdata.online/apis/toutiao/users/search/

- **Endpoint**: `GET /v1/toutiao/search/users`
- **ID**: `toutiao.search.users`
- **Price**: $0.022 per call · about 10 accounts per page
- **Returns**: a page of about 10 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery, Competitor monitoring

## Price

One call costs $0.022 and returns one page of about 10 accounts. Collecting 1,000 accounts takes about 100 calls, $2.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `科技`) |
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
curl -G "https://api.okdata.online/v1/toutiao/search/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=科技'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/toutiao/search/users",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "科技"},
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
const url = new URL('https://api.okdata.online/v1/toutiao/search/users');
url.searchParams.set('query', "科技");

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
    "capability": "toutiao.search.users",
    "query": "科技"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Toutiao account search and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3876512094",
        "url": "https://www.toutiao.com/c/user/3876512094/",
        "username": null,
        "name": "轻装徒步",
        "bio": "轻装，走远路。周更露营和徒步装备。",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "verified": true,
        "followers": 182300,
        "following": null,
        "posts": 486,
        "likes": 2310000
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
    "capability": "toutiao.search.users",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### How much does the Toutiao account search API cost?

One call costs $0.022 and returns one page of about 10 accounts. Collecting 1,000 accounts takes about 100 calls, $2.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Toutiao account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Toutiao; nothing is fetched with your own Toutiao account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Toutiao does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Toutiao endpoints

- [Toutiao creator search on Xingtu](https://okdata.online/apis/toutiao/xingtu/creators/search/): $0.0035 per call · about 20 creators per page
- [Toutiao article](https://okdata.online/apis/toutiao/articles/get/): $0.0025 per call
- [Toutiao video](https://okdata.online/apis/toutiao/videos/get/): $0.0025 per call
- [Toutiao comments](https://okdata.online/apis/toutiao/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [Toutiao account profile](https://okdata.online/apis/toutiao/users/get/): $0.0025 per call
- [Toutiao hot board](https://okdata.online/apis/toutiao/trends/list/): $0.0025 per call · about 50 board entries per page
- [Toutiao video transcript](https://okdata.online/apis/toutiao/videos/transcript/get/): $0.06 per call
- [Toutiao comment replies](https://okdata.online/apis/toutiao/comments/replies/list/): $0.035 per call · about 20 comments per page
- [Toutiao search](https://okdata.online/apis/toutiao/posts/search/): $0.022 per call · about 10 posts per page
- [Toutiao account posts](https://okdata.online/apis/toutiao/users/posts/list/): $0.0025 per call · about 20 posts per page
- [Toutiao search inside an account](https://okdata.online/apis/toutiao/users/posts/search/): $0.0025 per call · about 20 posts per page
