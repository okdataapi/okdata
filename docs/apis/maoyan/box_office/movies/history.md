# Maoyan box office of a film by day API

> One film's box office in China day by day from Maoyan Pro, oldest first, 30 days a page: the date, the box office in yuan and days since release; ext marks the release day and today's running figure. Without dates it runs from the release day, a year back at most.

Canonical page: https://okdata.online/apis/maoyan/box_office/movies/history/

- **Endpoint**: `GET /v1/maoyan/history/movie_box_office`
- **ID**: `maoyan.history.movie_box_office`
- **Price**: $0.06 per call · about 30 results per page
- **Returns**: a page of about 30 results (`data.items`, BoxOffice objects)
- **Status**: preview
- **Good for**: Trend research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 30 results. Collecting 1,000 results takes about 34 calls, $2.04 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Maoyan film ID (the id in the film lists) or the film link. (e.g. `1474442`) |
| `since` | string | no |  | First day (YYYY-MM-DD, Beijing time), at most a year back; the release day when left out. (e.g. `2026-10-01`) |
| `until` | string | no |  | Last day (YYYY-MM-DD, Beijing time); today when left out. (e.g. `2026-10-31`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [BoxOffice](https://okdata.online/docs/objects/box_office/).

| Field | Type | Description |
|---|---|---|
| `movie_id` | string | The film's ID on the platform; the film endpoints take it. |
| `title` | string | The film's title. |
| `date` | string | The day, YYYY-MM-DD in Beijing time. |
| `rank` | integer \| null | Place on that day's chart, from 1; null in a film's own day-by-day figures. |
| `box_office` | number \| null | That day's box office in currency units (yuan); today's is the takings so far. |
| `currency` | string \| null | ISO currency code. |
| `box_office_share` | number \| null | Share of that day's box office across all films, percent (28.8 means 28.8%). |
| `shows` | integer \| null | Shows that day. |
| `show_share` | number \| null | Share of all shows that day, percent. |
| `occupancy` | number \| null | Seats filled, percent. |
| `total_box_office` | number \| null | Box office since release, in currency units, rounded as the platform shows it. |
| `days_released` | integer \| null | Days since release; 1 is the release day. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/maoyan/history/movie_box_office" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1474442'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/history/movie_box_office",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1474442"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/history/movie_box_office');
url.searchParams.set('id', "1474442");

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
    "capability": "maoyan.history.movie_box_office",
    "id": "1474442"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Maoyan box office of a film by day and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "movie_id": "1552906",
        "title": "神探之痕迹",
        "date": "2026-10-05",
        "rank": 1,
        "box_office": 71152129,
        "currency": "CNY",
        "box_office_share": 68.2,
        "shows": 260405,
        "show_share": 52.1,
        "occupancy": 18.3,
        "total_box_office": 801000000,
        "days_released": 5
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
    "capability": "maoyan.history.movie_box_office",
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

### How much does the Maoyan box office of a film by day API cost?

One call costs $0.06 and returns one page of about 30 results. Collecting 1,000 results takes about 34 calls, $2.04 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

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
- [Maoyan title search](https://okdata.online/apis/maoyan/movies/search/): $0.06 per call · about 20 results per page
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
