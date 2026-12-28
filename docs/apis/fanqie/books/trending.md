# Fanqie Novel charts API

> The top 100 novels of one Fanqie category, 20 a page in chart order, on the most-read or the new-book chart for male or female readers: title and cover, with the author, category, readers and word count in ext, and the rank. Find the category numbers with fanqie.list.categories.

Canonical page: https://okdata.online/apis/fanqie/books/trending/

- **Endpoint**: `GET /v1/fanqie/trending/books`
- **ID**: `fanqie.trending.books`
- **Price**: $0.06 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, MediaTitle objects)
- **Status**: preview
- **Good for**: Trend research, Content research

## Price

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string | no |  | The category number from fanqie.list.categories, such as 1141 (西方奇幻); it must be one of the chosen audience's. Left out: 1141 for male readers, 1139 (古风世情) for female. (e.g. `1141`) |
| `audience` | string: male / female | no | `male` | male (the default) or female readers' charts. |
| `board` | string: reading / new | no | `reading` | reading: most read (the default); new: new books. |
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
curl "https://api.okdata.online/v1/fanqie/trending/books" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/fanqie/trending/books",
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
const url = new URL('https://api.okdata.online/v1/fanqie/trending/books');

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
    "capability": "fanqie.trending.books"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Fanqie Novel charts and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7654593151348247614",
        "url": "https://fanqienovel.com/page/7654593151348247614",
        "title": "人在诡异，靠第四天灾登顶至高",
        "original_title": null,
        "type": "novel",
        "year": null,
        "rating": null,
        "rating_max": null,
        "rating_count": null,
        "genres": [
          "西方奇幻",
          "系统",
          "穿越"
        ],
        "countries": null,
        "runtime_minutes": null,
        "poster_url": "https://p6-novel-sign.byteimg.com/example-cover.image",
        "summary": "穿越到诡异横行的异界，林恩发现自己成了一尊神力枯竭的伪神。",
        "directors": null,
        "cast": null,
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
    "capability": "fanqie.trending.books",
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

### How much does the Fanqie Novel charts API cost?

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Fanqie Novel (番茄小说) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Fanqie Novel (番茄小说); nothing is fetched with your own Fanqie Novel (番茄小说) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Fanqie Novel (番茄小说) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Fanqie Novel (番茄小说) endpoints

- [Fanqie Novel chart categories](https://okdata.online/apis/fanqie/categories/list/): $0.007 per call · about 40 results per page
- [Fanqie novel details](https://okdata.online/apis/fanqie/books/get/): $0.035 per call
