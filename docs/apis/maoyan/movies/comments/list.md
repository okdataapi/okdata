# Maoyan short reviews of a film API

> Short reviews of one film on Maoyan, newest first, 15 a page, back to about the newest 1,000; sort hot gives Maoyan's 10 top reviews in one page. Each has the text, stars out of 5 (Maoyan's 10-point score halved), time and likes, and verified_purchase is true where Maoyan marks the reviewer as a ticket buyer; ext has the 10-point score, the replies, whether it is marked as a spoiler and its tags. Reviewers are not named.

Canonical page: https://okdata.online/apis/maoyan/movies/comments/list/

- **Endpoint**: `GET /v1/maoyan/list/movie_comments`
- **ID**: `maoyan.list.movie_comments`
- **Price**: $0.035 per call · about 15 reviews per page
- **Returns**: a page of about 15 reviews (`data.items`, Review objects)
- **Status**: preview
- **Good for**: Word of mouth, Competitor monitoring

## Price

One call costs $0.035 and returns one page of about 15 reviews. Collecting 1,000 reviews takes about 67 calls, $2.345 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Maoyan film ID (the id in the film lists and search). Give id or url. (e.g. `1552906`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://m.maoyan.com/movie/1552906`) |
| `sort` | string: latest / hot | no | `latest` | latest: newest first (the default); hot: Maoyan's 10 top reviews, one page. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Review](https://okdata.online/docs/objects/review/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Review ID. |
| `product_id` | string | ID of the product reviewed. |
| `rating` | number \| null | Stars, 1 to 5. |
| `text` | string | Review text; empty when the buyer left only stars. |
| `translation` | string \| null | The review in English, as the store translates it; null where the store gives no translation. |
| `published_at` | string \| null | When it was posted, ISO 8601 in UTC (a day for platforms that show only the date). |
| `author_name` | string \| null | Reviewer name as the shop shows it, often masked. |
| `variant` | string \| null | The variant bought. |
| `images` | string[] \| null | Photos attached to the review. |
| `likes` | integer \| null | Likes on the review. |
| `verified_purchase` | boolean \| null | Whether the shop marks it as a verified purchase. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/maoyan/list/movie_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1552906'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/list/movie_comments",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1552906"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/maoyan/list/movie_comments');
url.searchParams.set('id', "1552906");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rating, row.text.slice(0, 80));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "maoyan.list.movie_comments",
    "id": "1552906"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Maoyan short reviews of a film, read the first two pages and sum up what buyers like and what they complain about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1231735382",
        "product_id": "1552906",
        "rating": 5,
        "text": "节奏紧凑，两个小时一点不拖，痕检的细节拍得很用心。",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-12-20T12:25:33Z",
        "author_name": null,
        "variant": null,
        "images": null,
        "likes": 9,
        "verified_purchase": true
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
    "capability": "maoyan.list.movie_comments",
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

### How much does the Maoyan short reviews of a film API cost?

One call costs $0.035 and returns one page of about 15 reviews. Collecting 1,000 reviews takes about 67 calls, $2.345 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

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
- [Maoyan show dates of a film](https://okdata.online/apis/maoyan/movies/dates/list/): $0.007 per call · about 14 results per page
- [Maoyan cinemas showing a film](https://okdata.online/apis/maoyan/movies/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters for a film](https://okdata.online/apis/maoyan/movies/cinemas/filters/list/): $0.007 per call · about 566 results per page
- [Maoyan cinemas in a city](https://okdata.online/apis/maoyan/cinemas/list/): $0.06 per call · about 100 results per page
- [Maoyan cinema filters](https://okdata.online/apis/maoyan/cinemas/filters/list/): $0.007 per call · about 589 results per page
- [Maoyan cinema showtimes and prices](https://okdata.online/apis/maoyan/cinemas/get/): $0.035 per call
- [Maoyan daily box office chart](https://okdata.online/apis/maoyan/box_office/daily/list/): $0.24 per call · about 155 results per page
- [Maoyan real-time box office](https://okdata.online/apis/maoyan/box_office/realtime/list/): $0.15 per call · about 102 results per page
- [Maoyan box office of a film by day](https://okdata.online/apis/maoyan/box_office/movies/history/): $0.06 per call · about 30 results per page
