# Bilibili Huahuo creator video figures API

> How a Bilibili creator's videos did over the last 180, 90 or 30 days, by UID, as Huahuo shows advertisers: videos published, Huahuo orders delivered, hot videos, times on Bilibili's weekly must-watch list and on its rankings, the share of videos by content area and by length, and the share of views by device (app, PC, TV, other); ext.above_peers has how many similar creators each count beats (0 to 1). Hit rates are bilibili.get.huahuo_creator_highlights.

Canonical page: https://okdata.online/apis/bilibili/huahuo/creators/metrics/get/

- **Endpoint**: `GET /v1/bilibili/get/huahuo_creator_metrics`
- **ID**: `bilibili.get.huahuo_creator_metrics`
- **Price**: $0.016 per call
- **Returns**: one HuahuoCreatorMetrics object (`data.item`)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.016 and returns one huahuo_creator_metrics. 1,000 lookups cost $16.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Bilibili UID (mid) of the creator, as in space.bilibili.com/<mid>. (e.g. `546195`) |
| `window` | string: 180d / 90d / 30d | no | `180d` | The period: the last 180 days (the default), 90 or 30 days. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [HuahuoCreatorMetrics](https://okdata.online/docs/objects/huahuo_creator_metrics/).

| Field | Type | Description |
|---|---|---|
| `creator_id` | string | The Bilibili UID (mid) of the creator. |
| `window` | string | The period the figures cover: the last 180, 90 or 30 days. |
| `videos` | integer \| null | Videos published in the period. |
| `orders` | integer \| null | Huahuo orders (商单) the creator delivered in the period. |
| `hot_videos` | integer \| null | Videos Huahuo counts as hot. |
| `hot_rate` | number \| null | Hot videos as a share of the videos, 0 to 1. |
| `breakout_videos` | integer \| null | Videos Huahuo counts as breakout hits (爆款). |
| `breakout_rate` | number \| null | Breakout hits as a share of the videos, 0 to 1. |
| `high_engagement_rate` | number \| null | The share of videos with high engagement, 0 to 1. |
| `weekly_picks` | integer \| null | Times the creator's videos made Bilibili's weekly must-watch list (每周必看). |
| `ranking_entries` | integer \| null | Times the creator's videos made Bilibili's rankings (排行榜). |
| `categories` | NamedShare[] \| null | The share of the videos in each content area (分区). |
| `durations` | NamedShare[] \| null | The share of the videos in each length band, in Huahuo's bands (10min以上 and so on). |
| `devices` | NamedShare[] \| null | The share of views on each device, in Huahuo's words: APP (the phone app), PC, OTT (TV) and OTHER. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/bilibili/get/huahuo_creator_metrics" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=546195'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/get/huahuo_creator_metrics",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "546195"},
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
const url = new URL('https://api.okdata.online/v1/bilibili/get/huahuo_creator_metrics');
url.searchParams.set('id', "546195");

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
    "capability": "bilibili.get.huahuo_creator_metrics",
    "id": "546195"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Bilibili Huahuo creator video figures and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "creator_id": null,
      "window": null,
      "videos": null,
      "orders": null,
      "hot_videos": null,
      "hot_rate": null,
      "breakout_videos": null,
      "breakout_rate": null,
      "high_engagement_rate": null,
      "weekly_picks": null,
      "ranking_entries": null,
      "categories": [
        {
          "name": null,
          "share": null
        }
      ],
      "durations": [
        {
          "name": null,
          "share": null
        }
      ],
      "devices": [
        {
          "name": null,
          "share": null
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "bilibili.get.huahuo_creator_metrics",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged; not_found here costs at least $0.016. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Bilibili Huahuo creator video figures API cost?

One call costs $0.016 and returns one huahuo_creator_metrics. 1,000 lookups cost $16.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/): $0.028 per call · about 20 creators per page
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
