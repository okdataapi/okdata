# Hongguo short-drama charts API

> One of Hongguo's seven charts, the top 100 in chart order, 20 a page: now showing by heat (the default), by rating, most reserved before release, new releases, most searched, must-watch picks or most bookmarked. Each series has its rank, title, synopsis, cover, tags and rating out of 10 with the number of ratings; ext has the episode count, the heat value (Hongguo shows no play counts), exact likes, bookmarks and shares, whether it is finished and paid, the figure the chart sorts by and the chart's update note. The reservations chart has the reservation count and expected release instead.

Canonical page: https://okdata.online/apis/hongguo/series/trending/

- **Endpoint**: `GET /v1/hongguo/trending/series`
- **ID**: `hongguo.trending.series`
- **Price**: $0.016 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Trend research, Competitor monitoring

## Price

One call costs $0.016 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `board` | string: hot / prestige / subscribe / new / hot_search / must_watch / followed | no | `hot` | hot: now showing, by heat (the default); prestige: by rating; subscribe: not yet released, by reservations; new: new releases; hot_search: most searched; must_watch: must-watch picks; followed: most bookmarked. |
| `type` | string: real / comic / ai | no |  | Only live-action (real), animated (comic) or AI-made (ai) dramas; all when left out. hot, hot_search and new take all three, must_watch and followed take real and ai, prestige and subscribe none. |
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
curl "https://api.okdata.online/v1/hongguo/trending/series" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/hongguo/trending/series",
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
const url = new URL('https://api.okdata.online/v1/hongguo/trending/series');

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
    "capability": "hongguo.trending.series"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Hongguo short-drama charts and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7714345386122431512",
        "url": "https://hongguoduanju.com/detail?series_id=7714345386122431512",
        "title": "与君朝朝赴明月",
        "original_title": null,
        "type": "short_drama",
        "year": null,
        "rating": 9.4,
        "rating_max": 10,
        "rating_count": null,
        "genres": [
          "古风爱情",
          "先婚后爱"
        ],
        "countries": null,
        "runtime_minutes": null,
        "poster_url": null,
        "summary": "乔韫代嫁到祁王府，与祁王从互相试探到相爱。",
        "directors": null,
        "cast": [
          "马秋元",
          "沉思"
        ],
        "rank": 1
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
    "capability": "hongguo.trending.series",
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

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Hongguo short-drama charts API cost?

One call costs $0.016 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Hongguo (Hongguo Short Drama) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Hongguo (Hongguo Short Drama); nothing is fetched with your own Hongguo (Hongguo Short Drama) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Hongguo (Hongguo Short Drama) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Hongguo (Hongguo Short Drama) endpoints

- [Hongguo series index](https://okdata.online/apis/hongguo/series/list/): $0.016 per call · about 500 results per page
- [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/): $0.016 per call · about 24 results per page
- [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/): $0.016 per call · about 100 results per page
- [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/): $0.016 per call · about 20 reviews per page
- [Hongguo episode likes and comments](https://okdata.online/apis/hongguo/episodes/metrics/): $0.0035 per call
- [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/): $0.016 per call · about 20 comments per page
- [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/): $0.016 per call · about 16 results per page
- [Hongguo series seasons](https://okdata.online/apis/hongguo/series/seasons/list/): $0.06 per call · about 10 results per page
- [Hongguo series search](https://okdata.online/apis/hongguo/series/search/): $0.06 per call · about 10 results per page
- [Hongguo community feed](https://okdata.online/apis/hongguo/community/posts/list/): $0.06 per call · about 10 posts per page
- [Hongguo community post](https://okdata.online/apis/hongguo/community/posts/get/): $0.035 per call
- [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/): $0.035 per call · about 10 comments per page
- [Hongguo community comment replies](https://okdata.online/apis/hongguo/community/comments/replies/list/): $0.035 per call · about 10 comments per page
- [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/): $0.016 per call · about 20 comments per page
- [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/): $0.016 per call · about 70 results per page
- [Hongguo series details](https://okdata.online/apis/hongguo/series/get/): $0.0035 per call
- [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/): $0.0035 per call · about 10 results per page
