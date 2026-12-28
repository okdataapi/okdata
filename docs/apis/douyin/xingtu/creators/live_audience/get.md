# Douyin Xingtu creator live audience API

> Who watches a Douyin creator's live streams, by Xingtu creator ID: viewers and share in each segment of gender, age, province, city, city tier, interest, phone brand and consumer group, as Xingtu shows advertisers. A share is the segment's count over the total of the segments listed. A creator Xingtu has no live viewers for answers not found. The creator's followers are douyin.get.xingtu_creator_audience.

Canonical page: https://okdata.online/apis/douyin/xingtu/creators/live_audience/get/

- **Endpoint**: `GET /v1/douyin/get/xingtu_creator_live_audience`
- **ID**: `douyin.get.xingtu_creator_live_audience`
- **Price**: $0.045 per call
- **Returns**: one Audience object (`data.item`)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.045 and returns one audience. 1,000 lookups cost $45.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Xingtu creator ID (digits), from the Xingtu creator or live anchor search; not the Douyin account ID. (e.g. `6720035903642796039`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Audience](https://okdata.online/docs/objects/audience/).

| Field | Type | Description |
|---|---|---|
| `creator_id` | string | The creator ID asked about. |
| `measured_at` | string \| null | The day the figures are of, as 00:00 China time. |
| `gender` | AudienceSegment[] \| null | By gender. |
| `age` | AudienceSegment[] \| null | By age group. |
| `province` | AudienceSegment[] \| null | By province. |
| `city` | AudienceSegment[] \| null | By city, the largest only. |
| `interest` | AudienceSegment[] \| null | By interest. |
| `device` | AudienceSegment[] \| null | By phone brand. |
| `city_tier` | AudienceSegment[] \| null | By city tier. |
| `crowd` | AudienceSegment[] \| null | By the consumer groups the platform sorts people into. |
| `purchase_category` | AudienceSegment[] \| null | By the category of goods bought. |
| `purchase_amount` | AudienceSegment[] \| null | By the amount spent per order. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/douyin/get/xingtu_creator_live_audience" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6720035903642796039'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin/get/xingtu_creator_live_audience",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6720035903642796039"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douyin/get/xingtu_creator_live_audience');
url.searchParams.set('id', "6720035903642796039");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douyin.get.xingtu_creator_live_audience",
    "id": "6720035903642796039"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douyin Xingtu creator live audience and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "creator_id": null,
      "measured_at": null,
      "gender": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "age": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "province": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "city": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "interest": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "device": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "city_tier": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "crowd": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "purchase_category": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ],
      "purchase_amount": [
        {
          "name": null,
          "share": null,
          "count": null
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.get.xingtu_creator_live_audience",
    "result_status": "complete",
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged; not_found here costs at least $0.045. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Douyin Xingtu creator live audience API cost?

One call costs $0.045 and returns one audience. 1,000 lookups cost $45.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Douyin Xingtu trend guides](https://okdata.online/apis/douyin/xingtu/trend_guides/list/): $0.005 per call · about 71 results per page
- [Douyin Xingtu marketing cases](https://okdata.online/apis/douyin/xingtu/marketing_cases/list/): $0.005 per call · about 25 results per page
- [Douyin Xingtu creator seeding](https://okdata.online/apis/douyin/xingtu/creators/seeding/get/): $0.045 per call
- [Douyin Xingtu creator order record](https://okdata.online/apis/douyin/xingtu/creators/cooperation/get/): $0.045 per call
- [Douyin Xingtu MCN agencies](https://okdata.online/apis/douyin/xingtu/mcns/search/): $0.012 per call · about 20 results per page
- [Douyin video retention by second](https://okdata.online/apis/douyin/videos/retention/get/): $0.007 per call
