# Hongguo series seasons API

> Every released season of one Hongguo series, from any season's ID, in season order: title, synopsis, cover, genre tags and rating out of 10; ext has the season number, episode count, heat value, likes, bookmarks and whether it is finished. For a series with seven or more seasons the platform lists only the first few and the one asked for. One answer.

Canonical page: https://okdata.online/apis/hongguo/series/seasons/list/

- **Endpoint**: `GET /v1/hongguo/list/series_seasons`
- **ID**: `hongguo.list.series_seasons`
- **Price**: $0.06 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The series ID: id in the Hongguo series lists, or the number in hongguoduanju.com/detail?series_id=<id>. (e.g. `7714345386122431512`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/hongguo/list/series_seasons" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7714345386122431512'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/hongguo/list/series_seasons",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7714345386122431512"},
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
const url = new URL('https://api.okdata.online/v1/hongguo/list/series_seasons');
url.searchParams.set('id', "7714345386122431512");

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
    "capability": "hongguo.list.series_seasons",
    "id": "7714345386122431512"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Hongguo series seasons and sum up what comes back.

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
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "hongguo.list.series_seasons",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Hongguo series seasons API cost?

One call costs $0.06 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $6.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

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
- [Hongguo series search](https://okdata.online/apis/hongguo/series/search/): $0.06 per call · about 10 results per page
- [Hongguo community feed](https://okdata.online/apis/hongguo/community/posts/list/): $0.06 per call · about 10 posts per page
- [Hongguo community post](https://okdata.online/apis/hongguo/community/posts/get/): $0.035 per call
- [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/): $0.035 per call · about 10 comments per page
- [Hongguo community comment replies](https://okdata.online/apis/hongguo/community/comments/replies/list/): $0.035 per call · about 10 comments per page
- [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/): $0.016 per call · about 20 comments per page
- [Hongguo performer's series](https://okdata.online/apis/hongguo/performers/series/list/): $0.016 per call · about 70 results per page
- [Hongguo short-drama charts](https://okdata.online/apis/hongguo/series/trending/): $0.016 per call · about 20 results per page
- [Hongguo series details](https://okdata.online/apis/hongguo/series/get/): $0.0035 per call
- [Hongguo search suggestions](https://okdata.online/apis/hongguo/keywords/related/): $0.0035 per call · about 10 results per page
