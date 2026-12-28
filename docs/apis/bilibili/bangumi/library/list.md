# Bilibili anime and film library API

> Browse Bilibili's library of anime (the default), Chinese anime, films, series, documentaries or variety shows, 20 a page, page after page: most followed (the default), most viewed, top rated, newest (by release date) or recently updated, or the other way round (least followed, least viewed, oldest, longest since an update; top rated has no reverse). Each title's season ID (ss…), link, title, kind, cover and rating out of 10 where it has one; ext has its media ID (for bilibili.list.all_bangumi_reviews), the line under the title, the figure Bilibili shows for the chosen sort (sort_label: 554.2万追番, 2.2亿次播放), the latest episode or release (全11话, 2022年6月30日上映), whether it is finished, its badge (大会员, 独家), whether it is for VIP members only, the first episode's ID (ep…) and how many titles the library holds. A short page is not the end.

Canonical page: https://okdata.online/apis/bilibili/bangumi/library/list/

- **Endpoint**: `GET /v1/bilibili/list/bangumi_library`
- **ID**: `bilibili.list.bangumi_library`
- **Price**: $0.045 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.045 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $2.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `type` | string: anime / chinese_anime / movie / documentary / tv_series / variety_show | no | `anime` | anime (the default), chinese_anime (国创), movie, documentary, tv_series or variety_show. |
| `sort` | string: most_followed / most_viewed / top_rated / newest / recently_updated / least_followed / least_viewed / oldest / least_recently_updated | no | `most_followed` | most_followed (the default), most_viewed, top_rated, newest (by release date) or recently_updated; or the other way round: least_followed, least_viewed, oldest or least_recently_updated (top_rated has no reverse). |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [MediaTitle](https://okdata.online/docs/objects/media_title/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The database's ID: the Douban subject ID, or the IMDb tt… ID. The other title endpoints take it. |
| `url` | string | The title's page. |
| `title` | string | Title, in the language asked for (Douban: Chinese). |
| `original_title` | string \| null | Title in its original language, where given. |
| `type` | string \| null | Kind of title in the database's words, lower snake case: movie, tv_series, tv_episode, short… |
| `year` | integer \| null | Release year (a series: the first year). |
| `rating` | number \| null | Average rating on the scale in rating_max; null when there are too few ratings. |
| `rating_max` | number \| null | Top of the rating scale (10 on both). |
| `rating_count` | integer \| null | How many people rated it. |
| `genres` | string[] \| null | Genres, in the database's words. |
| `countries` | string[] \| null | Countries of origin, in the database's words. |
| `runtime_minutes` | integer \| null | Running time in minutes. |
| `poster_url` | string \| null | Poster image. |
| `summary` | string \| null | Plot summary. |
| `directors` | string[] \| null | Directors, by credited name. |
| `cast` | string[] \| null | Leading cast, by credited name, in billing order. |
| `rank` | integer \| null | Place on the chart or board, from 1; null outside them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/bilibili/list/bangumi_library" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/list/bangumi_library",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/bilibili/list/bangumi_library');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "bilibili.list.bangumi_library"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Bilibili anime and film library and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "ss33802",
        "url": "https://www.bilibili.com/bangumi/play/ss33802",
        "title": "Re：从零开始的异世界生活 第二季 前半",
        "original_title": null,
        "type": "anime",
        "year": 2020,
        "rating": 9.7,
        "rating_max": 10,
        "rating_count": 126110,
        "genres": [
          "小说改",
          "穿越",
          "奇幻",
          "冒险"
        ],
        "countries": [
          "日本"
        ],
        "runtime_minutes": null,
        "poster_url": "https://i0.hdslb.com/bfs/bangumi/image/example.png",
        "summary": "我一定会拯救你。",
        "directors": [
          "渡边政治"
        ],
        "cast": [
          "小林裕介",
          "高桥李依"
        ],
        "rank": null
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
    "capability": "bilibili.list.bangumi_library",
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

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Bilibili anime and film library API cost?

One call costs $0.045 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $2.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.045.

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
- [Bilibili anime and film charts](https://okdata.online/apis/bilibili/bangumi/ranking/list/): $0.095 per call · about 100 results per page
- [Bilibili anime reviews, all of them](https://okdata.online/apis/bilibili/bangumi/reviews/all/list/): $0.022 per call · about 20 reviews per page
