# Bilibili Huahuo creator search API

> Bilibili creators on Huahuo, the official sponsorship marketplace, found by the content they make (keyword) or by name or UID, 20 a page: name, avatar, region, gender, followers and recent gain, average views, engagement rate, content tags and the rate card for integrated and custom videos (in yuan).

Canonical page: https://okdata.online/apis/bilibili/huahuo/creators/search/

- **Endpoint**: `GET /v1/bilibili/huahuo/creators/search`
- **ID**: `bilibili.huahuo.creators.search`
- **Price**: $0.028 per call · about 20 creators per page
- **Returns**: a page of about 20 creators (`data.items`, Creator objects)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.028 and returns one page of about 20 creators. Collecting 1,000 creators takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `露营`) |
| `by` | string: content / name | no | `content` | What the query matches: the content the creator makes (the default), or names and UIDs (comma-separated). |
| `sort` | string: followers / median_views / engagement_rate | no |  | Most followers, highest median views or highest engagement rate first; Huahuo's own order when left out. |
| `min_followers` | string | no |  | Only creators with at least this many followers. (e.g. `10000`) |
| `max_followers` | string | no |  | Only creators with at most this many followers. (e.g. `500000`) |
| `price_min` | string | no |  | Only creators whose standard rate is at least this many yuan. (e.g. `1000`) |
| `price_max` | string | no |  | Only creators whose standard rate is at most this many yuan. (e.g. `5000`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Creator](https://okdata.online/docs/objects/creator/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The marketplace's creator ID; the other marketplace endpoints take it. |
| `url` | string | The creator's page on the marketplace. |
| `account_id` | string \| null | The creator's own account ID on the platform, where the marketplace gives it: on Douyin the sec_uid (MS4w…) that douyin.users.get takes, on Xiaohongshu the user ID. |
| `username` | string \| null | Handle on the platform, where given. |
| `name` | string | Display name. |
| `avatar_url` | string \| null | Avatar image URL. |
| `location` | string \| null | Where the creator says they are. |
| `gender` | string \| null | The creator's gender as the marketplace lists it. |
| `followers` | integer \| null | Followers. |
| `categories` | string[] \| null | Content categories in the marketplace’s own words. |
| `engagement_rate` | number \| null | Interactions per view of recent posts, 0 to 1 (0.038 is 3.8%). |
| `median_views` | integer \| null | Median views or reads of recent everyday posts. |
| `median_engagements` | integer \| null | Median interactions (likes, comments, saves, shares) of recent everyday posts. |
| `rates` | Rate[] \| null | Published rates for sponsored work; null when the marketplace hides them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/bilibili/huahuo/creators/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/huahuo/creators/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "露营"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"], row["engagement_rate"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/bilibili/huahuo/creators/search');
url.searchParams.set('query', "露营");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers, row.engagement_rate);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "bilibili.huahuo.creators.search",
    "query": "露营"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Bilibili Huahuo creator search and shortlist ten creators with the best engagement for the money, with their rates.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "189467457",
        "url": "https://space.bilibili.com/189467457",
        "account_id": "189467457",
        "username": null,
        "name": "科技回声",
        "avatar_url": "https://cdn.example.com/avatar/creator.jpg",
        "location": "广东 广州",
        "gender": "male",
        "followers": 148258,
        "categories": [
          "科技",
          "数码"
        ],
        "engagement_rate": 0.0347,
        "median_views": null,
        "median_engagements": null,
        "rates": [
          {
            "type": "integrated_video",
            "name": "植入视频",
            "price": 6800,
            "currency": "CNY",
            "available": true,
            "settlement": "固定价格"
          }
        ]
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
    "capability": "bilibili.huahuo.creators.search",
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

### How much does the Bilibili Huahuo creator search API cost?

One call costs $0.028 and returns one page of about 20 creators. Collecting 1,000 creators takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Bilibili account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Bilibili; nothing is fetched with your own Bilibili account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Bilibili does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Bilibili endpoints

- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/): $0.0025 per call · about 20 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/): $0.0025 per call
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Bilibili dynamic detail](https://okdata.online/apis/bilibili/dynamics/get/): $0.0025 per call
- [Bilibili dynamic comments](https://okdata.online/apis/bilibili/dynamics/comments/list/): $0.0035 per call · about 20 comments per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/): $0.0025 per call · about 50 board entries per page
- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/): $0.0025 per call
- [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/): $0.0025 per call · about 30 videos per page
- [Bilibili comment replies](https://okdata.online/apis/bilibili/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/): $0.0025 per call · about 20 videos per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/): $0.016 per call
- [Bilibili Huahuo follower history](https://okdata.online/apis/bilibili/huahuo/creators/followers/history/): $0.016 per call
- [Bilibili Huahuo similar creators](https://okdata.online/apis/bilibili/huahuo/creators/similar/): $0.016 per call · about 20 creators per page
- [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/): $0.016 per call · about 50 creators per page
- [Bilibili live room](https://okdata.online/apis/bilibili/live/rooms/get/): $0.0025 per call
- [Bilibili account live status](https://okdata.online/apis/bilibili/live/users/get/): $0.0025 per call
- [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/): $0.075 per call
- [Bilibili video subtitles](https://okdata.online/apis/bilibili/videos/transcript/get/): $0.005 per call
- [Bilibili video speech to text](https://okdata.online/apis/bilibili/videos/asr/get/): $0.06 per call
- [Bilibili account search](https://okdata.online/apis/bilibili/users/search/): $0.0025 per call · about 20 accounts per page
- [Bilibili video and audio tracks](https://okdata.online/apis/bilibili/videos/media/get/): $0.005 per call
- [Bilibili related videos](https://okdata.online/apis/bilibili/videos/related/list/): $0.06 per call · about 40 posts per page
- [Bilibili weekly must-watch](https://okdata.online/apis/bilibili/videos/weekly/list/): $0.06 per call · about 50 posts per page
- [Bilibili must-see classics](https://okdata.online/apis/bilibili/videos/classics/list/): $0.06 per call · about 100 posts per page
- [Bilibili account collections](https://okdata.online/apis/bilibili/users/collections/list/): $0.06 per call · about 20 results per page
- [Bilibili collection videos](https://okdata.online/apis/bilibili/collections/videos/list/): $0.06 per call · about 30 videos per page
- [Bilibili dynamic comment replies](https://okdata.online/apis/bilibili/dynamics/comments/replies/list/): $0.035 per call · about 20 comments per page
- [Bilibili anime or series](https://okdata.online/apis/bilibili/bangumi/get/): $0.0025 per call
- [Bilibili episode comments](https://okdata.online/apis/bilibili/bangumi/comments/list/): $0.0025 per call · about 20 comments per page
- [Bilibili account dynamics](https://okdata.online/apis/bilibili/users/dynamics/list/): $0.0025 per call · about 12 posts per page
- [Bilibili game page](https://okdata.online/apis/bilibili/games/get/): $0.0025 per call
- [Bilibili game rating](https://okdata.online/apis/bilibili/games/review_summary/get/): $0.0025 per call
- [Bilibili game reviews](https://okdata.online/apis/bilibili/games/reviews/list/): $0.0025 per call · about 10 reviews per page
- [Bilibili game review replies](https://okdata.online/apis/bilibili/games/reviews/replies/list/): $0.0025 per call · about 10 comments per page
- [Bilibili game search](https://okdata.online/apis/bilibili/games/search/): $0.0025 per call · about 20 products per page
- [Bilibili game boards](https://okdata.online/apis/bilibili/games/trending/): $0.0025 per call · about 20 products per page
- [Bilibili Huahuo product board](https://okdata.online/apis/bilibili/huahuo/products/trending/): $0.016 per call · about 90 products per page
- [Bilibili Huahuo video board](https://okdata.online/apis/bilibili/huahuo/videos/trending/): $0.016 per call · about 15 videos per page
- [Bilibili game test schedule](https://okdata.online/apis/bilibili/games/tests/list/): $0.0025 per call · about 20 products per page
- [Bilibili related games](https://okdata.online/apis/bilibili/games/related/list/): $0.0025 per call · about 10 products per page
- [Bilibili game guide search](https://okdata.online/apis/bilibili/games/guides/search/): $0.0025 per call · about 20 posts per page
- [Bilibili home feed](https://okdata.online/apis/bilibili/home/videos/list/): $0.0025 per call · about 8 videos per page
- [Bilibili Huahuo seeding creator board](https://okdata.online/apis/bilibili/huahuo/creators/seeding/trending/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo commerce creator board](https://okdata.online/apis/bilibili/huahuo/creators/commerce/trending/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creators selling a product](https://okdata.online/apis/bilibili/huahuo/products/creators/list/): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creator's recent videos](https://okdata.online/apis/bilibili/huahuo/creators/videos/list/): $0.016 per call · about 10 videos per page
- [Bilibili Huahuo creator video figures](https://okdata.online/apis/bilibili/huahuo/creators/metrics/get/): $0.016 per call
- [Bilibili Huahuo creator hit rates](https://okdata.online/apis/bilibili/huahuo/creators/highlights/get/): $0.016 per call
- [Bilibili anime reviews](https://okdata.online/apis/bilibili/bangumi/reviews/list/): $0.005 per call · about 6 reviews per page
- [Bilibili anime schedule](https://okdata.online/apis/bilibili/bangumi/schedule/list/): $0.095 per call · about 50 results per page
- [Bilibili Manga charts](https://okdata.online/apis/bilibili/manga/trending/): $0.095 per call · about 50 results per page
- [Bilibili topic posts](https://okdata.online/apis/bilibili/topics/posts/list/): $0.06 per call · about 20 posts per page
- [Bilibili rankings](https://okdata.online/apis/bilibili/videos/ranking/list/): $0.016 per call · about 100 posts per page
- [Bilibili videos in a sub-section](https://okdata.online/apis/bilibili/categories/videos/list/): $0.028 per call · about 50 videos per page
- [Bilibili live rooms now](https://okdata.online/apis/bilibili/live/rooms/list/): $0.028 per call · about 30 results per page
- [Bilibili topic search](https://okdata.online/apis/bilibili/topics/search/): $0.06 per call · about 20 results per page
- [Bilibili topic](https://okdata.online/apis/bilibili/topics/get/): $0.0025 per call
- [Bilibili search suggestions](https://okdata.online/apis/bilibili/keywords/related/): $0.0025 per call · about 10 results per page
- [Bilibili's ticketed events](https://okdata.online/apis/bilibili/events/list/): $0.028 per call · about 16 results per page
- [Bilibili event and its tickets](https://okdata.online/apis/bilibili/events/get/): $0.0025 per call
- [Bilibili season episodes](https://okdata.online/apis/bilibili/bangumi/episodes/list/): $0.028 per call · about 20 posts per page
- [Bilibili anime and film library](https://okdata.online/apis/bilibili/bangumi/library/list/): $0.045 per call · about 20 results per page
- [Bilibili anime and film charts](https://okdata.online/apis/bilibili/bangumi/ranking/list/): $0.095 per call · about 100 results per page
- [Bilibili anime reviews, all of them](https://okdata.online/apis/bilibili/bangumi/reviews/all/list/): $0.022 per call · about 20 reviews per page
