# X top accounts board API

> X's leading accounts, ranked once a day: the top 200 overall or in one field, 20 a page and up to 10 pages. Each has its rank, name, handle (username, the one x.get.user takes), profile link and followers, rounded as the ranking shows them (such as 114.3M); ext has the account type when the ranking gives one, the content categories, the ranking's score (up to 10,000), the recent change in followers in percent (ext.follower_growth_percent) and the board's day. A day's board is out the next morning, China time, and a field's some hours later; until then the latest is the day before's. Past days back to 2026-09-20.

Canonical page: https://okdata.online/apis/x/users/trending/

- **Endpoint**: `GET /v1/x/trending/users`
- **ID**: `x.trending.users`
- **Price**: $0.022 per call · about 20 accounts per page
- **Returns**: a page of about 20 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery, Trend research

## Price

One call costs $0.022 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: business / automotive / design / aviation / ecommerce / education / engineering / entertainment / environment / family / fashion_beauty / finance / food / gaming / health / equestrian / science / sports / tech / travel / visual_arts / wellness / home_diy / careers / legal / marketing / music / pets | no |  | The field: business, automotive (cars and motorsport), design, aviation, ecommerce, education, engineering, entertainment, environment (and energy), family (and parenting), fashion_beauty, finance, food (and drink), gaming, health (and medicine), equestrian (ranching and horses), science, sports (and fitness), tech, travel (and outdoors), visual_arts, wellness (healthy living), home_diy, careers (and HR), legal, marketing, music or pets; every field when left out. |
| `date` | string | no |  | The board's day, YYYY-MM-DD in China time, 2026-09-20 or later; the latest when left out or not out yet. (e.g. `2026-12-20`) |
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
curl "https://api.okdata.online/v1/x/trending/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/x/trending/users",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/x/trending/users');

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
    "capability": "x.trending.users"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use X top accounts board and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1450012345678901248",
        "url": "https://x.com/trailkit",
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
    "capability": "x.trending.users",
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

### How much does the X top accounts board API cost?

One call costs $0.022 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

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
- [X community search](https://okdata.online/apis/x/communities/search/): $0.0025 per call · about 20 results per page
- [X account reposts](https://okdata.online/apis/x/users/reposts/list/): $0.0025 per call · about 20 posts per page
- [X account live status](https://okdata.online/apis/x/live/users/get/): $0.0025 per call
- [X video transcript](https://okdata.online/apis/x/posts/transcript/get/): $0.06 per call
- [X account media posts](https://okdata.online/apis/x/users/media/list/): $0.0035 per call · about 20 posts per page
- [X account replies](https://okdata.online/apis/x/users/replies/list/): $0.0035 per call · about 20 posts per page
- [X list details](https://okdata.online/apis/x/lists/get/): $0.035 per call
- [X most viewed posts of the week](https://okdata.online/apis/x/posts/trending/): $0.0035 per call · about 20 posts per page
