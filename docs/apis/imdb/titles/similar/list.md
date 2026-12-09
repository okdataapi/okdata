# IMDb "More like this" API

> Titles IMDb recommends alongside a title: title, type, year, rating and poster.

Canonical page: https://okdata.online/apis/imdb/titles/similar/list/

- **Endpoint**: `GET /v1/imdb/titles/similar/list`
- **ID**: `imdb.titles.similar.list`
- **Price**: $0.015 per call · about 12 results per page
- **Returns**: a page of about 12 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.015 and returns one page of about 12 results. Collecting 1,000 results takes about 84 calls, $1.26 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The IMDb title ID (tt…), as in imdb.com/title/<id>/. (e.g. `tt0111161`) |
| `lang` | string: en_US / fr_CA / fr_FR / de_DE / hi_IN / it_IT / pt_BR / es_ES / es_US / es_MX | no | `en_US` | Language and country of the answer. |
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
curl -G "https://api.okdata.online/v1/imdb/titles/similar/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=tt0111161'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/imdb/titles/similar/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "tt0111161"},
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
const url = new URL('https://api.okdata.online/v1/imdb/titles/similar/list');
url.searchParams.set('id', "tt0111161");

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
    "capability": "imdb.titles.similar.list",
    "id": "tt0111161"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use IMDb "More like this" and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "tt0111161",
        "url": "https://www.imdb.com/title/tt0111161/",
        "title": "The Shawshank Redemption",
        "original_title": "The Shawshank Redemption",
        "type": "movie",
        "year": 1994,
        "rating": 9.3,
        "rating_max": 10,
        "rating_count": 3100000,
        "genres": [
          "Drama"
        ],
        "countries": [
          "United States"
        ],
        "runtime_minutes": 142,
        "poster_url": "https://m.media-amazon.com/images/M/poster.jpg",
        "summary": "Two imprisoned men bond over a number of years.",
        "directors": [
          "Frank Darabont"
        ],
        "cast": [
          "Tim Robbins",
          "Morgan Freeman"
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
    "capability": "imdb.titles.similar.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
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

### How much does the IMDb "More like this" API cost?

One call costs $0.015 and returns one page of about 12 results. Collecting 1,000 results takes about 84 calls, $1.26 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.015.

### Do I need a IMDb account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from IMDb; nothing is fetched with your own IMDb account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if IMDb does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More IMDb endpoints

- [IMDb title details](https://okdata.online/apis/imdb/titles/get/): $0.015 per call
- [IMDb title basics](https://okdata.online/apis/imdb/titles/base/get/): $0.015 per call
- [IMDb extended details](https://okdata.online/apis/imdb/titles/extended/get/): $0.015 per call
- [IMDb title overview](https://okdata.online/apis/imdb/titles/overview/get/): $0.015 per call
- [IMDb top cast and crew](https://okdata.online/apis/imdb/titles/credits/get/): $0.015 per call
- [IMDb plot](https://okdata.online/apis/imdb/titles/plot/get/): $0.015 per call
- [IMDb "Did you know"](https://okdata.online/apis/imdb/titles/trivia/get/): $0.015 per call
- [IMDb critic reviews summary](https://okdata.online/apis/imdb/titles/critics/get/): $0.015 per call
- [IMDb awards summary](https://okdata.online/apis/imdb/titles/awards/get/): $0.015 per call
- [IMDb user reviews summary](https://okdata.online/apis/imdb/titles/user_reviews/get/): $0.015 per call
- [IMDb box office](https://okdata.online/apis/imdb/titles/box_office/get/): $0.015 per call
- [IMDb release expectation](https://okdata.online/apis/imdb/titles/release/get/): $0.015 per call
- [IMDb countries of origin](https://okdata.online/apis/imdb/titles/countries/get/): $0.015 per call
- [IMDb contribution questions](https://okdata.online/apis/imdb/titles/contribution_questions/get/): $0.015 per call
- [IMDb Top 250](https://okdata.online/apis/imdb/charts/titles/list/): $0.015 per call · about 250 results per page
- [IMDb streaming picks](https://okdata.online/apis/imdb/streaming/titles/list/): $0.015 per call · about 20 results per page
- [IMDb news](https://okdata.online/apis/imdb/news/list/): $0.015 per call · about 20 posts per page
