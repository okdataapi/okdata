# Douyin account live status API

> Whether a Douyin account is live right now, by its account ID (sec_uid) or profile link. When it is: the room number and link, title, start time, people in the room now, the cover and the host's followers; depending on the answer, also the likes or the people who have come in since it started (meta.unavailable lists what an answer lacks). A reading can stay the same for up to about five minutes. When it is not: status offline and the account.

Canonical page: https://okdata.online/apis/douyin/live/users/get/

- **Endpoint**: `GET /v1/douyin/live/users/get`
- **ID**: `douyin.live.users.get`
- **Price**: $0.005 per call
- **Returns**: one LiveRoom object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.005 and returns one live_room. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The account ID (sec_uid, starts with MS4wLjAB), as douyin.users.get takes it. Give id or url. (e.g. `MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4`) |
| `url` | string | no |  | A douyin.com/user/… profile link, as copied. (e.g. `https://www.douyin.com/user/MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [LiveRoom](https://okdata.online/docs/objects/live_room/).

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | The room's ID; the endpoints that read a room take it. Null where the platform names no room: an account that is not live, or a board entry that links to the host only. |
| `url` | string \| null | The room's web page; null where the platform gives the room none. |
| `status` | string | live: streaming now. offline: not streaming (the other fields then describe the last session, where the platform still shows it). |
| `title` | string \| null | The room's title as the host set it. |
| `category` | string \| null | The room's category or game, in the platform's words (Twitch's game, Bilibili's area); null where the platform gives none. |
| `cover_url` | string \| null | Cover image. |
| `host` | AccountRef | The host's public account. |
| `started_at` | string \| null | When the current (or last) session started, ISO 8601 in UTC. |
| `rank` | integer \| null | Place on the board, from 1; null outside boards. |
| `metrics` | LiveMetrics | Room-level counts at fetch time; a count the platform does not show is null. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/douyin/live/users/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin/live/users/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["status"], row["title"], row["metrics"]["viewers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douyin/live/users/get');
url.searchParams.set('id', "MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.status, row.title, row.metrics.viewers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douyin.live.users.get",
    "id": "MS4wLjABAAAAcud_llwUN1kpfpzeb3Xqbq8nsRwU7lxVzg3OSv31hNMPz95UspEw1L53dX-UDrE4"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douyin account live status and tell me whether it is live now, how many people are watching and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "80017709309",
      "url": "https://live.douyin.com/80017709309",
      "status": "live",
      "title": "冬季露营装备专场",
      "category": null,
      "cover_url": "https://cdn.example.com/live/cover.jpg",
      "host": {
        "id": "MS4wLjABAAAAq8Xw2mKpT0",
        "username": "qingzhuang_tubu",
        "name": "轻装徒步",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 182300,
        "verified": null
      },
      "started_at": "2026-11-19T01:12:00Z",
      "rank": null,
      "metrics": {
        "viewers": 5553,
        "total_viewers": null,
        "likes": 274097,
        "heat": null,
        "products": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.live.users.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    },
    "unavailable": {
      "metrics.total_viewers": "capability",
      "metrics.products": "capability",
      "host.verified": "capability"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Douyin account live status API cost?

One call costs $0.005 and returns one live_room. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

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
