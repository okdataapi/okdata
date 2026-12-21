# Maoyan title search API

> Titles on Maoyan matching title words, mostly films but also series and shows, 20 a page in Maoyan's order: title, English title, type, the rating out of 10 once rated, genres, directors, leads, running time, release year, countries and poster; ext has the want-to-see count, the release date and label, formats, other names and the showing status in a city (Beijing unless city_id is given). The match is loose, so similar titles come back too. The ID goes to maoyan.get.movie and maoyan.list.movie_comments.

Canonical page: https://okdata.online/apis/maoyan/movies/search/

- **Endpoint**: `GET /v1/maoyan/search/movies`
- **ID**: `maoyan.search.movies`
- **Price**: $0.06 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Title words in Chinese or English, up to 50 characters. (e.g. `沙丘`) |
| `city_id` | string | no |  | Optional: the city the showing status is for (maoyan.list.cities); Beijing when left out. The titles found are the same in every city. (e.g. `1`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/maoyan/search/movies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=沙丘'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/search/movies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "沙丘"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/search/movies');
url.searchParams.set('query', "沙丘");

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
    "capability": "maoyan.search.movies",
    "query": "沙丘"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Maoyan title search and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1552906",
        "url": "https://m.maoyan.com/asgard/movie/1552906",
        "title": "神探之痕迹",
        "original_title": "TRACES OF JUSTICE",
        "type": "movie",
        "year": 2026,
        "rating": 9.6,
        "rating_max": 10,
        "rating_count": 122008,
        "genres": [
          "犯罪"
        ],
        "countries": [
          "中国大陆"
        ],
        "runtime_minutes": 140,
        "poster_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/example.jpg",
        "summary": "一名技术员潜心多年，成为屡开先例的痕检专家，和法医、刑警一起侦破多起陈年重案。",
        "directors": [
          "陈思诚"
        ],
        "cast": [
          "张译",
          "马丽",
          "陈明昊"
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
    "capability": "maoyan.search.movies",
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

### How much does the Maoyan title search API cost?

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Maoyan (猫眼) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Maoyan (猫眼); nothing is fetched with your own Maoyan (猫眼) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Maoyan (猫眼) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Maoyan (猫眼) endpoints

- [Maoyan cities](https://okdata.online/apis/maoyan/cities/list/): $0.007 per call · about 1174 results per page
- [Maoyan films now showing](https://okdata.online/apis/maoyan/movies/showing/list/): $0.06 per call · about 86 results per page
- [Maoyan films coming soon](https://okdata.online/apis/maoyan/movies/upcoming/list/): $0.48 per call · about 128 results per page
- [Maoyan most anticipated films](https://okdata.online/apis/maoyan/movies/anticipated/list/): $0.035 per call · about 10 results per page
- [Maoyan film details](https://okdata.online/apis/maoyan/movies/get/): $0.035 per call
- [Maoyan short reviews of a film](https://okdata.online/apis/maoyan/movies/comments/list/): $0.035 per call · about 15 reviews per page
- [Maoyan show dates of a film](https://okdata.online/apis/maoyan/movies/dates/list/): $0.007 per call · about 14 results per page
- [Maoyan cinemas showing a film](https://okdata.online/apis/maoyan/movies/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters for a film](https://okdata.online/apis/maoyan/movies/cinemas/filters/list/): $0.007 per call · about 566 results per page
- [Maoyan cinemas in a city](https://okdata.online/apis/maoyan/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters](https://okdata.online/apis/maoyan/cinemas/filters/list/): $0.007 per call · about 589 results per page
- [Maoyan cinema showtimes and prices](https://okdata.online/apis/maoyan/cinemas/get/): $0.035 per call
- [Maoyan daily box office chart](https://okdata.online/apis/maoyan/box_office/daily/list/): $0.24 per call · about 155 results per page
- [Maoyan real-time box office](https://okdata.online/apis/maoyan/box_office/realtime/list/): $0.15 per call · about 102 results per page
- [Maoyan box office of a film by day](https://okdata.online/apis/maoyan/box_office/movies/history/): $0.06 per call · about 30 results per page
