# Zhihu user search API

> People and organisations matching keywords, 20 a page: name and follower count, with answer and article counts, upvotes received and whether it is an organisation under ext. The headline is in the profile (zhihu.users.get).

Canonical page: https://okdata.online/apis/zhihu/users/search/

- **Endpoint**: `GET /v1/zhihu/search/users`
- **ID**: `zhihu.search.users`
- **Price**: $0.0025 per call · about 20 accounts per page
- **Returns**: a page of about 20 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery, Competitor monitoring

## Price

One call costs $0.0025 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `人民日报`) |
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
curl -G "https://api.okdata.online/v1/zhihu/search/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=人民日报'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/search/users",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "人民日报"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/search/users');
url.searchParams.set('query', "人民日报");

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
    "capability": "zhihu.search.users",
    "query": "人民日报"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhihu user search and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "b32409944256dfd62a963434fcda6aa9",
        "url": "https://www.zhihu.com/people/qingzhuang-tubu",
        "username": "qingzhuang-tubu",
        "name": "轻装徒步",
        "bio": "轻装，走远路。",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "verified": true,
        "followers": 182300,
        "following": 312,
        "posts": 486,
        "likes": 2310000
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
    "capability": "zhihu.search.users",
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

### How much does the Zhihu user search API cost?

One call costs $0.0025 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Zhihu account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhihu; nothing is fetched with your own Zhihu account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhihu does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhihu endpoints

- [Zhihu search](https://okdata.online/apis/zhihu/posts/search/): $0.0025 per call · about 20 posts per page
- [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu question detail](https://okdata.online/apis/zhihu/questions/get/): $0.0025 per call
- [Zhihu related questions](https://okdata.online/apis/zhihu/questions/related/list/): $0.0025 per call · about 5 posts per page
- [Zhihu answer detail](https://okdata.online/apis/zhihu/answers/get/): $0.0025 per call
- [Zhihu answer comments](https://okdata.online/apis/zhihu/answers/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu comment replies](https://okdata.online/apis/zhihu/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Zhihu article detail](https://okdata.online/apis/zhihu/articles/get/): $0.0025 per call
- [Zhihu column articles](https://okdata.online/apis/zhihu/columns/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu pin detail](https://okdata.online/apis/zhihu/pins/get/): $0.0025 per call
- [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/): $0.0025 per call · about 30 board entries per page
- [Zhihu user profile](https://okdata.online/apis/zhihu/users/get/): $0.0025 per call
- [Zhihu user answers](https://okdata.online/apis/zhihu/users/answers/list/): $0.0025 per call · about 20 posts per page
- [Zhihu user articles](https://okdata.online/apis/zhihu/users/articles/list/): $0.0025 per call · about 20 articles per page
- [Zhihu user pins](https://okdata.online/apis/zhihu/users/pins/list/): $0.0025 per call · about 20 posts per page
- [Zhihu topic search](https://okdata.online/apis/zhihu/topics/search/): $0.0025 per call · about 20 results per page
- [Zhihu search suggestions](https://okdata.online/apis/zhihu/keywords/related/): $0.022 per call · about 10 results per page
- [Zhihu user questions](https://okdata.online/apis/zhihu/users/questions/list/): $0.06 per call · about 20 posts per page
- [Zhihu user columns](https://okdata.online/apis/zhihu/users/columns/list/): $0.06 per call · about 20 results per page
- [Zhihu user collections](https://okdata.online/apis/zhihu/users/collections/list/): $0.06 per call · about 20 results per page
- [Zhihu collection items](https://okdata.online/apis/zhihu/collections/items/list/): $0.06 per call · about 20 posts per page
- [Zhihu column search](https://okdata.online/apis/zhihu/columns/search/): $0.0025 per call · about 20 results per page
- [Zhihu pin comments](https://okdata.online/apis/zhihu/pins/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu question comments](https://okdata.online/apis/zhihu/questions/comments/list/): $0.0025 per call · about 10 comments per page
- [Zhihu article comments](https://okdata.online/apis/zhihu/articles/comments/list/): $0.0025 per call · about 20 comments per page
- [Zhihu AI answer](https://okdata.online/apis/zhihu/ai_answers/get/): $0.012 per call
- [Zhihu video search](https://okdata.online/apis/zhihu/videos/search/): $0.0025 per call · about 20 videos per page
- [Zhihu paper search](https://okdata.online/apis/zhihu/papers/search/): $0.0025 per call · about 20 posts per page
- [Zhihu e-book search](https://okdata.online/apis/zhihu/ebooks/search/): $0.0025 per call · about 20 posts per page
- [Zhihu paid story search (盐选)](https://okdata.online/apis/zhihu/paid_stories/search/): $0.0025 per call · about 20 posts per page
- [Articles Zhihu recommends next to an article](https://okdata.online/apis/zhihu/articles/related/): $0.0025 per call · about 12 articles per page
- [Zhihu search discoveries](https://okdata.online/apis/zhihu/search_discoveries/list/): $0.0025 per call · about 12 board entries per page
- [A Zhihu account's included articles](https://okdata.online/apis/zhihu/users/included_articles/list/): $0.0025 per call · about 20 posts per page
- [Zhihu home feed](https://okdata.online/apis/zhihu/home/posts/list/): $0.0025 per call · about 6 posts per page
- [Zhihu hot searches with heat](https://okdata.online/apis/zhihu/hot_searches/list/): $0.022 per call · about 30 board entries per page
