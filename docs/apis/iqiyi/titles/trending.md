# iQIYI hot lists API

> One of the 11 hot lists on iQIYI's search page, 20 titles in one answer: trending (the default), TV series, short dramas, free, movies, variety shows, animation, kids, comic dramas, documentaries or knowledge. Each has its rank, album ID, title, poster, type, and the year or iQIYI's score out of 10 and the leading cast where the list shows them; ext has iQIYI's heat score (not views), the note the list shows beside it (an update time such as 今日19:30更新, or a badge such as 荣誉殿堂) and the list's own labels. url is iQIYI's search for the title.

Canonical page: https://okdata.online/apis/iqiyi/titles/trending/

- **Endpoint**: `GET /v1/iqiyi/trending/titles`
- **ID**: `iqiyi.trending.titles`
- **Price**: $0.045 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.045 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $2.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: trending / tv_series / short_drama / free / movie / variety_shows / animation / kids / comic_drama / documentary / knowledge | no | `trending` | Which list: trending (the default), tv_series, short_drama, free, movie, variety_shows, animation, kids, comic_drama, documentary or knowledge. |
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
curl "https://api.okdata.online/v1/iqiyi/trending/titles" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/iqiyi/trending/titles",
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
const url = new URL('https://api.okdata.online/v1/iqiyi/trending/titles');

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
    "capability": "iqiyi.trending.titles"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use iQIYI hot lists and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2832146796149801",
        "url": "https://www.iqiyi.com/so/q_%E5%BF%83%E8%AF%89",
        "title": "心诉",
        "original_title": null,
        "type": "tv_series",
        "year": 2026,
        "rating": null,
        "rating_max": null,
        "rating_count": null,
        "genres": null,
        "countries": null,
        "runtime_minutes": null,
        "poster_url": "https://pic6.iqiyipic.com/image/example.jpg",
        "summary": null,
        "directors": null,
        "cast": [
          "王阳",
          "孙千"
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
    "capability": "iqiyi.trending.titles",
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

### How much does the iQIYI hot lists API cost?

One call costs $0.045 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $2.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.045.

### Do I need a iQiyi account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from iQiyi; nothing is fetched with your own iQiyi account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if iQiyi does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More iQiyi endpoints

- [iQiyi video search](https://okdata.online/apis/iqiyi/videos/search/): $0.0035 per call · about 20 videos per page
- [iQIYI International title search](https://okdata.online/apis/iqiyi/titles/search/): $0.0035 per call · about 10 results per page
- [iQIYI video details](https://okdata.online/apis/iqiyi/videos/get/): $0.0035 per call
- [iQIYI trending searches](https://okdata.online/apis/iqiyi/trends/list/): $0.007 per call · about 20 board entries per page
- [iQIYI search suggestions](https://okdata.online/apis/iqiyi/keywords/related/): $0.007 per call · about 20 results per page
- [iQIYI catalog by category](https://okdata.online/apis/iqiyi/titles/list/): $0.095 per call · about 48 results per page
- [iQIYI episodes of a show](https://okdata.online/apis/iqiyi/titles/episodes/list/): $0.0035 per call · about 50 posts per page
