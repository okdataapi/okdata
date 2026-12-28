# YouTube channel search API

> Find channels by keywords, 20 a page in YouTube's order: channel ID, name, the start of the description, avatar and subscribers (rounded as YouTube shows them). No handle or badge here; youtube.channels.get gives the badge.

Canonical page: https://okdata.online/apis/youtube/channels/search/

- **Endpoint**: `GET /v1/youtube/search/channels`
- **ID**: `youtube.search.channels`
- **Price**: $0.005 per call · about 20 accounts per page
- **Returns**: a page of about 20 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery, Competitor monitoring

## Price

One call costs $0.005 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `nasa`) |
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
curl -G "https://api.okdata.online/v1/youtube/search/channels" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=nasa'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/youtube/search/channels",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "nasa"},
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
const url = new URL('https://api.okdata.online/v1/youtube/search/channels');
url.searchParams.set('query', "nasa");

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
    "capability": "youtube.search.channels",
    "query": "nasa"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use YouTube channel search and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "UCa1b2c3d4e5f6g7h8i9j0kL",
        "url": "https://www.youtube.com/@trailkit",
        "username": "@trailkit",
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
    "capability": "youtube.search.channels",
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

### How much does the YouTube channel search API cost?

One call costs $0.005 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a YouTube account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from YouTube; nothing is fetched with your own YouTube account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if YouTube does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More YouTube endpoints

- [YouTube video search](https://okdata.online/apis/youtube/videos/search/): $0.005 per call · about 20 videos per page
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/): $0.005 per call
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/): $0.005 per call
- [YouTube comment replies](https://okdata.online/apis/youtube/comments/replies/list/): $0.0025 per call · about 10 comments per page
- [YouTube channel posts](https://okdata.online/apis/youtube/channels/posts/list/): $0.005 per call · about 10 posts per page
- [YouTube post detail](https://okdata.online/apis/youtube/posts/get/): $0.0025 per call
- [YouTube channel profile](https://okdata.online/apis/youtube/channels/get/): $0.005 per call
- [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/): $0.0025 per call · about 30 videos per page
- [YouTube Shorts search](https://okdata.online/apis/youtube/shorts/search/): $0.0025 per call · about 50 posts per page
- [YouTube channel playlists](https://okdata.online/apis/youtube/channels/playlists/list/): $0.0025 per call · about 30 results per page
- [YouTube playlist videos](https://okdata.online/apis/youtube/playlists/videos/list/): $0.0025 per call · about 100 videos per page
- [YouTube related videos](https://okdata.online/apis/youtube/videos/related/list/): $0.0025 per call · about 20 posts per page
- [YouTube search suggestions](https://okdata.online/apis/youtube/suggestions/list/): $0.0025 per call · about 14 board entries per page
- [YouTube channel live streams](https://okdata.online/apis/youtube/channels/lives/list/): $0.0025 per call · about 30 posts per page
- [YouTube channel post comments](https://okdata.online/apis/youtube/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [YouTube channel post comment replies](https://okdata.online/apis/youtube/posts/comments/replies/list/): $0.0025 per call · about 10 comments per page
- [YouTube recommended Shorts](https://okdata.online/apis/youtube/shorts/recommended/list/): $0.0025 per call · about 10 posts per page
- [YouTube top games](https://okdata.online/apis/youtube/games/trending/): $0.06 per call · about 50 board entries per page
- [A YouTube game's live streams](https://okdata.online/apis/youtube/games/lives/list/): $0.06 per call · about 50 results per page
- [YouTube Music charts](https://okdata.online/apis/youtube/music/charts/list/): $0.06 per call · about 20 results per page
- [YouTube Music new releases](https://okdata.online/apis/youtube/music/releases/list/): $0.06 per call · about 50 results per page
- [YouTube hashtag videos](https://okdata.online/apis/youtube/hashtags/videos/list/): $0.0025 per call · about 36 videos per page
- [Search inside a YouTube channel](https://okdata.online/apis/youtube/channels/videos/search/): $0.0025 per call · about 30 videos per page
- [YouTube trending Shorts](https://okdata.online/apis/youtube/shorts/trending/): $0.005 per call · about 35 posts per page
