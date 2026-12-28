# Facebook Page search API

> Public Facebook Pages (businesses, brands, public figures) matching keywords: name, handle, link, picture, verification, followers, the Page category (ext.category) and the line Facebook shows under it (ext.summary). id is the numeric Page ID that facebook.pages.posts.list takes.

Canonical page: https://okdata.online/apis/facebook/pages/search/

- **Endpoint**: `GET /v1/facebook/search/pages`
- **ID**: `facebook.search.pages`
- **Price**: $0.0035 per call · about 10 accounts per page
- **Returns**: a page of about 10 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Creator discovery

## Price

One call costs $0.0035 and returns one page of about 10 accounts. Collecting 1,000 accounts takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `coffee roasters`) |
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
curl -G "https://api.okdata.online/v1/facebook/search/pages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=coffee roasters'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/search/pages",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "coffee roasters"},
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
const url = new URL('https://api.okdata.online/v1/facebook/search/pages');
url.searchParams.set('query', "coffee roasters");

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
    "capability": "facebook.search.pages",
    "query": "coffee roasters"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Facebook Page search and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "100064812345678",
        "url": "https://www.facebook.com/trailkit",
        "username": "trailkit",
        "name": "Trail Kit",
        "bio": "Light packs, long walks.",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "verified": true,
        "followers": 182300,
        "following": 312,
        "posts": 486,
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
    "capability": "facebook.search.pages",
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

### How much does the Facebook Page search API cost?

One call costs $0.0035 and returns one page of about 10 accounts. Collecting 1,000 accounts takes about 100 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Facebook account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Facebook; nothing is fetched with your own Facebook account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Facebook does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Facebook endpoints

- [Facebook post search](https://okdata.online/apis/facebook/posts/search/): $0.075 per call · about 10 posts per page
- [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/): $0.075 per call
- [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/): $0.075 per call · about 3 posts per page
- [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/): $0.075 per call · about 10 comments per page
- [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/): $0.005 per call
- [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/): $0.005 per call · about 5 posts per page
- [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/): $0.005 per call · about 10 posts per page
- [Facebook post detail](https://okdata.online/apis/facebook/posts/get/): $0.005 per call
- [Facebook Marketplace search](https://okdata.online/apis/facebook/marketplace/items/search/): $0.0035 per call · about 20 products per page
- [Facebook Marketplace listing](https://okdata.online/apis/facebook/marketplace/items/get/): $0.0025 per call
- [Facebook event](https://okdata.online/apis/facebook/events/get/): $0.0025 per call
- [Facebook event search](https://okdata.online/apis/facebook/events/search/): $0.0025 per call · about 10 results per page
- [Facebook Page events](https://okdata.online/apis/facebook/pages/events/list/): $0.0025 per call · about 8 results per page
- [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Facebook Answers page](https://okdata.online/apis/facebook/answers/get/): $0.005 per call
- [Facebook page videos](https://okdata.online/apis/facebook/pages/videos/list/): $0.005 per call · about 10 videos per page
