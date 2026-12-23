# Douban title details API

> A film or series on Douban by subject ID: rating and its count, year, genres, countries, runtime, directors, cast and plot.

Canonical page: https://okdata.online/apis/douban/titles/get/

- **Endpoint**: `GET /v1/douban/titles/get`
- **ID**: `douban.titles.get`
- **Price**: $0.035 per call
- **Returns**: one MediaTitle object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.035 and returns one media_title. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Douban subject ID: the number in movie.douban.com/subject/<id>/. (e.g. `37657706`) |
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
curl -G "https://api.okdata.online/v1/douban/titles/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=37657706'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douban/titles/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "37657706"},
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
const url = new URL('https://api.okdata.online/v1/douban/titles/get');
url.searchParams.set('id', "37657706");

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
    "capability": "douban.titles.get",
    "id": "37657706"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Douban title details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "37657706",
      "url": "https://movie.douban.com/subject/37657706/",
      "title": "余命一年买男人",
      "original_title": null,
      "type": "movie",
      "year": 2026,
      "rating": 6.1,
      "rating_max": 10,
      "rating_count": 1612,
      "genres": [
        "剧情",
        "爱情"
      ],
      "countries": [
        "日本"
      ],
      "runtime_minutes": null,
      "poster_url": "https://m.media-amazon.com/images/M/poster.jpg",
      "summary": null,
      "directors": [
        "风间太树"
      ],
      "cast": [
        "柴崎幸",
        "赤楚卫二"
      ],
      "rank": 1
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douban.titles.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the Douban title details API cost?

One call costs $0.035 and returns one media_title. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Douban Movie account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Douban Movie; nothing is fetched with your own Douban Movie account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Douban Movie does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Douban Movie endpoints

- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/): $0.035 per call · about 20 results per page
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/): $0.035 per call · about 20 results per page
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/): $0.035 per call · about 20 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/): $0.035 per call
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/): $0.035 per call · about 20 reviews per page
- [Douban official charts](https://okdata.online/apis/douban/charts/titles/list/): $0.016 per call · about 20 results per page
- [Douban group profile](https://okdata.online/apis/douban/groups/get/): $0.0025 per call
- [Douban group topics](https://okdata.online/apis/douban/groups/topics/list/): $0.06 per call · about 20 posts per page
- [Douban group topic](https://okdata.online/apis/douban/groups/topics/get/): $0.0035 per call
- [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/): $0.0035 per call · about 100 comments per page
