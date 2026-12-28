# Douyin index: account top videos API

> The top videos 巨量算数 lists for a Douyin account over up to 30 days, by its numeric ID: up to 20, most liked first, with caption, link, day published, likes, comments, shares and the followers each brought. The tool mostly picks from the last day or two of the span, so end it on the day you want. One page; no plays.

Canonical page: https://okdata.online/apis/douyin/index/creators/videos/list/

- **Endpoint**: `GET /v1/douyin/list/index_creator_videos`
- **ID**: `douyin.list.index_creator_videos`
- **Price**: $0.0025 per call · about 20 videos per page
- **Returns**: a page of about 20 videos (`data.items`, Post objects)
- **Status**: stable
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.0025 and returns one page of about 20 videos. Collecting 1,000 videos takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The account's numeric Douyin ID (uid). Not the MS4w… sec_uid and not the Douyin handle: it is ext.uid in douyin.users.get with view=full. Accounts with only a few hundred followers have no index data. (e.g. `104255897823`) |
| `since` | string | yes |  | The first day wanted, as an ISO date or time: the China-time (UTC+8) calendar day it falls on. (e.g. `2026-10-01T00:00:00Z`) |
| `until` | string | yes |  | The last day wanted, read the same way; at most 30 days after since. (e.g. `2026-10-31T00:00:00Z`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Post](https://okdata.online/docs/objects/post/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Post ID on the platform. |
| `url` | string | Link to the post. |
| `type` | string | What kind of post it is. |
| `title` | string \| null | Title, where the platform has one (videos, notes, articles). |
| `text` | string | Caption, body or description as plain text; articles come as Markdown. |
| `lang` | string \| null | Language code, as reported or detected. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC; null only where the platform gives no time (wechat_mp.articles.metrics, wechat_channels.videos.metrics, youtube.channels.videos.list with type=short) or left it out of an answer (youtube.videos.get now and then), then listed in meta.unavailable. Never an empty string. |
| `author` | AccountRef | Who posted it. |
| `metrics` | Metrics | Counts at fetch time; a count the platform hides is null. |
| `images` | string[] \| null | Image URLs for image posts and notes. |
| `hashtags` | string[] \| null | Hashtags or topics, without the # sign. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/douyin/list/index_creator_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=104255897823' \
  --data-urlencode 'since=2026-10-01T00:00:00Z' \
  --data-urlencode 'until=2026-10-31T00:00:00Z'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin/list/index_creator_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "104255897823", "since": "2026-10-01T00:00:00Z", "until": "2026-10-31T00:00:00Z"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douyin/list/index_creator_videos');
url.searchParams.set('id', "104255897823");
url.searchParams.set('since', "2026-10-01T00:00:00Z");
url.searchParams.set('until', "2026-10-31T00:00:00Z");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douyin.list.index_creator_videos",
    "id": "104255897823",
    "since": "2026-10-01T00:00:00Z",
    "until": "2026-10-31T00:00:00Z"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douyin index: account top videos and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7436185237401447690",
        "url": "https://www.douyin.com/video/7436185237401447690",
        "type": "video",
        "title": null,
        "text": "两晚山里露营，装备清单都在这了 #露营 #户外装备",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "MS4wLjABAAAAq8Xw2mKpT0",
          "username": "qingzhuang_tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": 2210,
          "favorites": 9650,
          "reposts": null
        },
        "images": null,
        "hashtags": [
          "露营",
          "户外装备"
        ]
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
    "capability": "douyin.list.index_creator_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged; not_found here costs at least $0.0025. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Douyin index: account top videos API cost?

One call costs $0.0025 and returns one page of about 20 videos. Collecting 1,000 videos takes about 50 calls, $0.125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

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
- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/): $0.005 per call · about 20 creators per page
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
