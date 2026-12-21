# Bangumi subject details API

> One Bangumi subject by ID or link: titles, kind, year, the 10-point rating and its vote count, Bangumi rank, cover and synopsis; ext has the date, format, episodes or volumes, tags and how many users want, are on or finished it.

Canonical page: https://okdata.online/apis/bangumi/subjects/get/

- **Endpoint**: `GET /v1/bangumi/get/subject`
- **ID**: `bangumi.get.subject`
- **Price**: $0.035 per call
- **Returns**: one MediaTitle object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.035 and returns one media_title. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The subject ID, the number in bgm.tv/subject/<id>. Give id or url. (e.g. `253`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://bgm.tv/subject/253`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/bangumi/get/subject" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=253'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bangumi/get/subject",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "253"},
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
const url = new URL('https://api.okdata.online/v1/bangumi/get/subject');
url.searchParams.set('id', "253");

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
    "capability": "bangumi.get.subject",
    "id": "253"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Bangumi subject details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "253",
      "url": "https://bgm.tv/subject/253",
      "title": "星际牛仔",
      "original_title": "カウボーイビバップ",
      "type": "anime",
      "year": 1998,
      "rating": 9.1,
      "rating_max": 10,
      "rating_count": 15000,
      "genres": null,
      "countries": null,
      "runtime_minutes": null,
      "poster_url": "https://lain.bgm.tv/pic/cover/l/example/253.jpg",
      "summary": "2071 年，赏金猎人斯派克和杰特驾驶飞船「Bebop」号在太阳系里追捕通缉犯。",
      "directors": null,
      "cast": null,
      "rank": 1
    }
  },
  "warnings": [],
  "meta": {
    "capability": "bangumi.get.subject",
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

### How much does the Bangumi subject details API cost?

One call costs $0.035 and returns one media_title. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Bangumi (番组计划) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Bangumi (番组计划); nothing is fetched with your own Bangumi (番组计划) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Bangumi (番组计划) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Bangumi (番组计划) endpoints

- [Bangumi subject search](https://okdata.online/apis/bangumi/subjects/search/): $0.06 per call · about 20 results per page
