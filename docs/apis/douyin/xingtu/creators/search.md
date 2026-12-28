# Douyin Xingtu creator search API

> Find Douyin creators on Xingtu, the official creator marketplace, by what they post or by name, filtered by followers, recent engagement rate and gender. Each with followers, 30-day engagement rate and median views, content categories and what an integrated and a custom video cost (in yuan).

Canonical page: https://okdata.online/apis/douyin/xingtu/creators/search/

- **Endpoint**: `GET /v1/douyin/search/xingtu_creators`
- **ID**: `douyin.search.xingtu_creators`
- **Price**: $0.005 per call · about 20 creators per page
- **Returns**: a page of about 20 creators (`data.items`, Creator objects)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.005 and returns one page of about 20 creators. Collecting 1,000 creators takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `户外`) |
| `search_by` | string: content / name | no | `content` | Match the words against what creators post (the default) or against their names. |
| `followers_min` | integer | no |  | At least this many followers. (e.g. `100000`) |
| `followers_max` | integer | no |  | At most this many followers. (e.g. `500000`) |
| `engagement_min` | integer | no |  | Engagement rate of the last 30 days at least this, in percent: 3 means 3%. (e.g. `3`) |
| `gender` | string: female / male | no |  | Only female or only male creators. |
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
curl -G "https://api.okdata.online/v1/douyin/search/xingtu_creators" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=户外'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin/search/xingtu_creators",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "户外"},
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
const url = new URL('https://api.okdata.online/v1/douyin/search/xingtu_creators');
url.searchParams.set('query', "户外");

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
    "capability": "douyin.search.xingtu_creators",
    "query": "户外"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douyin Xingtu creator search and shortlist ten creators with the best engagement for the money, with their rates.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7283826197740388415",
        "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/7283826197740388415",
        "account_id": "MS4wLjABAAAADCLMXvMISjsdNz2uITW-Jhir0LZCy31nBIgahVn-yIc",
        "username": "shaka521",
        "name": "二许趣野营",
        "avatar_url": "https://cdn.example.com/avatar/creator.jpg",
        "location": "天津",
        "gender": "male",
        "followers": 103008,
        "categories": [
          "户外运动",
          "户外露营"
        ],
        "engagement_rate": 0.0384,
        "median_views": 15231,
        "median_engagements": 1601,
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
    "capability": "douyin.search.xingtu_creators",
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

### How much does the Douyin Xingtu creator search API cost?

One call costs $0.005 and returns one page of about 20 creators. Collecting 1,000 creators takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a Douyin account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douyin; nothing is fetched with your own Douyin account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douyin does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douyin endpoints

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/): $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/): $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/): $0.0025 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/): $0.0025 per call · about 20 videos per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/): $0.0025 per call · about 50 board entries per page
- [Douyin Xingtu creator rate card](https://okdata.online/apis/douyin/xingtu/creators/rates/get/): $0.045 per call
- [Douyin comment replies](https://okdata.online/apis/douyin/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Douyin hashtag videos](https://okdata.online/apis/douyin/hashtags/videos/list/): $0.0025 per call · about 10 videos per page
- [Douyin account search](https://okdata.online/apis/douyin/users/search/): $0.0025 per call · about 30 accounts per page
- [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/): $0.0025 per call
- [Douyin related videos](https://okdata.online/apis/douyin/videos/related/): $0.0025 per call · about 10 videos per page
- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/): $0.0025 per call · about 9 videos per page
- [Douyin search suggestions](https://okdata.online/apis/douyin/keywords/related/): $0.022 per call · about 10 results per page
- [Douyin index: brand trends](https://okdata.online/apis/douyin/index/brands/history/): $0.0025 per call
- [Douyin index: brand vs industry](https://okdata.online/apis/douyin/index/brands/metrics/): $0.0025 per call
- [Douyin index: account top videos](https://okdata.online/apis/douyin/index/creators/videos/list/): $0.0025 per call · about 20 videos per page
- [Douyin index: account followers](https://okdata.online/apis/douyin/index/creators/audience/get/): $0.0025 per call
- [Douyin index: account daily averages](https://okdata.online/apis/douyin/index/creators/metrics/): $0.0025 per call
- [Douyin index: keyword audience](https://okdata.online/apis/douyin/index/keywords/audience/get/): $0.0025 per call
- [Douyin index: keyword trends](https://okdata.online/apis/douyin/index/keywords/history/): $0.007 per call · about 1 results per page
- [Douyin index: related keywords](https://okdata.online/apis/douyin/index/keywords/related/): $0.0025 per call · about 170 results per page
- [Douyin index: live hot topics](https://okdata.online/apis/douyin/index/trends/list/): $0.0025 per call · about 30 board entries per page
- [Douyin index: top videos for a keyword](https://okdata.online/apis/douyin/index/videos/search/): $0.0025 per call · about 20 videos per page
- [Douyin account growth](https://okdata.online/apis/douyin/users/history/): $0.0025 per call
- [Douyin Xingtu creator profile](https://okdata.online/apis/douyin/xingtu/creators/get/): $0.005 per call
- [Douyin Xingtu creator audience](https://okdata.online/apis/douyin/xingtu/creators/audience/get/): $0.005 per call
- [Douyin Xingtu creator reach](https://okdata.online/apis/douyin/xingtu/creators/metrics/): $0.005 per call
- [Douyin Xingtu creator videos](https://okdata.online/apis/douyin/xingtu/creators/videos/list/): $0.009 per call · about 20 videos per page
- [Douyin Xingtu creator keywords](https://okdata.online/apis/douyin/xingtu/creators/keywords/get/): $0.0025 per call
- [Douyin Xingtu creator scores](https://okdata.online/apis/douyin/xingtu/creators/scores/get/): $0.009 per call
- [Douyin Xingtu creator content mix](https://okdata.online/apis/douyin/xingtu/creators/content_mix/get/): $0.005 per call
- [Douyin Xingtu creator conversion](https://okdata.online/apis/douyin/xingtu/creators/conversion/get/): $0.005 per call
- [Douyin Xingtu marketing calendar](https://okdata.online/apis/douyin/xingtu/campaigns/list/): $0.005 per call · about 40 results per page
- [Douyin Xingtu video report](https://okdata.online/apis/douyin/xingtu/videos/get/): $0.005 per call
- [Douyin Xingtu creator comment keywords](https://okdata.online/apis/douyin/xingtu/creators/comment_keywords/get/): $0.0025 per call
- [Douyin Xingtu creator converting videos](https://okdata.online/apis/douyin/xingtu/creators/conversion_videos/list/): $0.005 per call · about 10 results per page
- [Douyin Xingtu similar creators](https://okdata.online/apis/douyin/xingtu/creators/similar/): $0.0035 per call · about 12 creators per page
- [Douyin Xingtu creator boards](https://okdata.online/apis/douyin/xingtu/creators/trending/): $0.0025 per call · about 5 creators per page
- [Douyin Xingtu campaign](https://okdata.online/apis/douyin/xingtu/campaigns/get/): $0.0025 per call
- [Douyin live room](https://okdata.online/apis/douyin/live/rooms/get/): $0.0025 per call
- [Douyin account live status](https://okdata.online/apis/douyin/live/users/get/): $0.005 per call
- [Douyin live streamer boards](https://okdata.online/apis/douyin/live/streamers/trending/): $0.007 per call · about 100 results per page
- [Douyin streamer live figures](https://okdata.online/apis/douyin/live/streamers/metrics/): $0.06 per call
- [Douyin image post search](https://okdata.online/apis/douyin/image_posts/search/): $0.045 per call · about 10 posts per page
- [Douyin live search](https://okdata.online/apis/douyin/live/rooms/search/): $0.075 per call · about 10 results per page
- [Douyin video transcript](https://okdata.online/apis/douyin/videos/transcript/get/): $0.06 per call
- [Douyin image post text](https://okdata.online/apis/douyin/notes/text/get/): $0.009 per call
- [Douyin video on-screen text](https://okdata.online/apis/douyin/videos/screen_text/get/): $0.016 per call
- [Douyin hashtag search](https://okdata.online/apis/douyin/hashtags/search/): $0.022 per call · about 20 results per page
- [Douyin music search](https://okdata.online/apis/douyin/music/search/): $0.022 per call · about 10 results per page
- [Douyin music detail](https://okdata.online/apis/douyin/music/get/): $0.0025 per call
- [Douyin video and image files](https://okdata.online/apis/douyin/videos/media/get/): $0.0025 per call
- [Douyin hotspot boards](https://okdata.online/apis/douyin/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Douyin trending hashtags](https://okdata.online/apis/douyin/hashtags/trending/): $0.0025 per call · about 20 results per page
- [Douyin hot accounts](https://okdata.online/apis/douyin/users/trending/): $0.0025 per call · about 20 accounts per page
- [Douyin music chart](https://okdata.online/apis/douyin/music/trending/): $0.0025 per call · about 50 results per page
- [Douyin videos using a sound](https://okdata.online/apis/douyin/music/videos/list/): $0.0025 per call · about 20 videos per page
- [Douyin collection detail](https://okdata.online/apis/douyin/mixes/get/): $0.0025 per call
- [Douyin collection videos](https://okdata.online/apis/douyin/mixes/videos/list/): $0.0025 per call · about 15 videos per page
- [Douyin short drama detail](https://okdata.online/apis/douyin/series/get/): $0.0025 per call
- [Douyin short drama episodes](https://okdata.online/apis/douyin/series/videos/list/): $0.0025 per call · about 15 videos per page
- [Douyin video comment keywords](https://okdata.online/apis/douyin/videos/comment_keywords/list/): $0.0025 per call · about 20 board entries per page
- [Douyin video bullet comments](https://okdata.online/apis/douyin/videos/danmaku/list/): $0.0025 per call · about 50 results per page
- [Douyin trending effects](https://okdata.online/apis/douyin/props/trending/): $0.0025 per call · about 20 board entries per page
- [Douyin brand boards](https://okdata.online/apis/douyin/brands/trending/): $0.0025 per call · about 30 board entries per page
- [Douyin hashtag detail](https://okdata.online/apis/douyin/hashtags/get/): $0.0025 per call
- [Douyin account's short dramas](https://okdata.online/apis/douyin/users/series/list/): $0.0025 per call · about 20 results per page
- [Douyin account's collections](https://okdata.online/apis/douyin/users/mixes/list/): $0.0025 per call · about 20 results per page
- [Douyin recommended videos](https://okdata.online/apis/douyin/videos/recommended/list/): $0.0025 per call · about 16 posts per page
- [Douyin index: creators like this one](https://okdata.online/apis/douyin/index/creators/similar/): $0.0035 per call · about 20 creators per page
- [Hashtags a Douyin account's fans watch](https://okdata.online/apis/douyin/users/fans/interest_topics/list/): $0.0025 per call · about 20 results per page
- [Accounts a Douyin account's fans also follow](https://okdata.online/apis/douyin/users/fans/interest_accounts/list/): $0.0025 per call · about 20 accounts per page
- [What a Douyin account's fans search](https://okdata.online/apis/douyin/users/fans/interest_searches/list/): $0.0025 per call · about 100 board entries per page
- [Douyin video stats by day](https://okdata.online/apis/douyin/videos/history/): $0.007 per call
- [Douyin index: a video](https://okdata.online/apis/douyin/videos/index/): $0.0025 per call
- [Douyin index: hot keywords and topics by vertical](https://okdata.online/apis/douyin/index/verticals/trending/): $0.0025 per call · about 50 board entries per page
- [Douyin index: hot topic detail](https://okdata.online/apis/douyin/index/hotspots/get/): $0.0025 per call
- [Douyin short-drama board](https://okdata.online/apis/douyin/series/trending/): $0.0025 per call · about 16 results per page
- [Douyin hot boards over the last hours](https://okdata.online/apis/douyin/hotspots/history/): $0.0025 per call · about 300 board entries per page
- [Douyin category video boards](https://okdata.online/apis/douyin/categories/videos/trending/): $0.022 per call · about 50 videos per page
- [Douyin creator campaigns](https://okdata.online/apis/douyin/creator/campaigns/list/): $0.0025 per call · about 15 results per page
- [Douyin creator campaign](https://okdata.online/apis/douyin/creator/campaigns/get/): $0.0025 per call
- [Douyin creator courses](https://okdata.online/apis/douyin/creator/courses/list/): $0.0025 per call · about 24 posts per page
- [Douyin hot-spot calendar](https://okdata.online/apis/douyin/hot_calendar/list/): $0.0025 per call · about 20 results per page
- [Douyin hot-spot calendar event](https://okdata.online/apis/douyin/hot_calendar/get/): $0.0025 per call
- [Douyin trend report search](https://okdata.online/apis/douyin/index/reports/search/): $0.0025 per call · about 16 posts per page
- [Douyin trend report](https://okdata.online/apis/douyin/index/reports/get/): $0.0025 per call
- [Related Douyin trend reports](https://okdata.online/apis/douyin/index/reports/related/): $0.0025 per call · about 4 posts per page
- [Douyin comment search](https://okdata.online/apis/douyin/comments/search/): $0.022 per call · about 10 comments per page
- [Douyin experience search](https://okdata.online/apis/douyin/experiences/search/): $0.022 per call · about 10 posts per page
- [Douyin DOU+ video boards](https://okdata.online/apis/douyin/douplus/videos/trending/): $0.0025 per call · about 40 videos per page
- [Douyin DOU+ creator search](https://okdata.online/apis/douyin/douplus/creators/search/): $0.0025 per call · about 20 accounts per page
- [Douyin hot word videos](https://okdata.online/apis/douyin/hotspots/words/videos/list/): $0.005 per call · about 30 videos per page
- [Douyin account metrics](https://okdata.online/apis/douyin/users/metrics/): $0.0035 per call
- [Douyin Xingtu creator connected users](https://okdata.online/apis/douyin/xingtu/creators/links/get/): $0.045 per call
- [Douyin Xingtu creator connected-user sources](https://okdata.online/apis/douyin/xingtu/creators/link_sources/get/): $0.045 per call
- [Douyin Xingtu creator order industries](https://okdata.online/apis/douyin/xingtu/creators/order_industries/get/): $0.045 per call
- [Douyin Xingtu creator top products](https://okdata.online/apis/douyin/xingtu/creators/products/list/): $0.06 per call · about 10 products per page
- [Douyin Xingtu live anchor search](https://okdata.online/apis/douyin/xingtu/anchors/search/): $0.0025 per call · about 20 creators per page
- [Douyin Xingtu creator live audience](https://okdata.online/apis/douyin/xingtu/creators/live_audience/get/): $0.045 per call
- [Douyin Xingtu trend guides](https://okdata.online/apis/douyin/xingtu/trend_guides/list/): $0.005 per call · about 71 results per page
- [Douyin Xingtu marketing cases](https://okdata.online/apis/douyin/xingtu/marketing_cases/list/): $0.005 per call · about 25 results per page
- [Douyin Xingtu creator seeding](https://okdata.online/apis/douyin/xingtu/creators/seeding/get/): $0.045 per call
- [Douyin Xingtu creator order record](https://okdata.online/apis/douyin/xingtu/creators/cooperation/get/): $0.045 per call
- [Douyin Xingtu MCN agencies](https://okdata.online/apis/douyin/xingtu/mcns/search/): $0.012 per call · about 20 results per page
- [Douyin video retention by second](https://okdata.online/apis/douyin/videos/retention/get/): $0.007 per call
