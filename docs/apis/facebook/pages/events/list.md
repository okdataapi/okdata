# Facebook Page events API

> The events a public Facebook Page hosts, coming and past, by the Page's ID, username or link, up to 8 a page: name, start time, venue and city, the host, online, past or canceled, and the cover picture.

Canonical page: https://okdata.online/apis/facebook/pages/events/list/

- **Endpoint**: `GET /v1/facebook/list/page_events`
- **ID**: `facebook.list.page_events`
- **Price**: $0.0025 per call · about 8 results per page
- **Returns**: a page of about 8 results (`data.items`, Event objects)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0025 and returns one page of about 8 results. Collecting 1,000 results takes about 125 calls, $0.3125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Page's numeric ID (from facebook.get.page, or author.id in search results) or its username. Give id or url. (e.g. `100064755308500`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.facebook.com/brickyardoldtown`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Event](https://okdata.online/docs/objects/event/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The event ID; facebook.get.event takes it. |
| `url` | string | The event page. |
| `name` | string | The event's name. |
| `description` | string \| null | What the host wrote about it; null in lists that do not carry it. |
| `starts_at` | string \| null | When it starts, ISO 8601 in UTC; null where the platform gives only a date (ext.start_date). |
| `ends_at` | string \| null | When it ends, ISO 8601 in UTC, where the event lists an end. |
| `place_name` | string \| null | Where it happens, as the platform names the venue. |
| `address` | string \| null | The venue's address, where given. |
| `city` | string \| null | The venue's city, where given. |
| `online` | boolean \| null | Whether it happens online. |
| `canceled` | boolean \| null | Whether the host canceled it. |
| `host` | AccountRef \| null | Who hosts it: the first host the event names. |
| `going` | integer \| null | People going, where shown. |
| `interested` | integer \| null | People interested, where shown. |
| `responded` | integer \| null | Going and interested together, as the event page counts them. |
| `image_url` | string \| null | The event's cover picture. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/facebook/list/page_events" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100064755308500'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/list/page_events",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100064755308500"},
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
const url = new URL('https://api.okdata.online/v1/facebook/list/page_events');
url.searchParams.set('id', "100064755308500");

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
    "capability": "facebook.list.page_events",
    "id": "100064755308500"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Facebook Page events and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1427648265972246",
        "url": "https://www.facebook.com/events/1427648265972246/",
        "name": "Trail Kit night hike",
        "description": "A guided night hike, headlamps provided.",
        "starts_at": "2027-02-20T19:00:00Z",
        "ends_at": "2027-02-20T22:00:00Z",
        "place_name": "Bear Mountain State Park",
        "address": "Palisades Pkwy, Bear Mountain, NY 10911, United States",
        "city": "Bear Mountain, New York",
        "online": false,
        "canceled": false,
        "host": {
          "id": "100064812345678",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "going": 48,
        "interested": 219,
        "responded": 267,
        "image_url": "https://scontent.example.com/fb/event.jpg"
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
    "capability": "facebook.list.page_events",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Facebook Page events API cost?

One call costs $0.0025 and returns one page of about 8 results. Collecting 1,000 results takes about 125 calls, $0.3125 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Facebook account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Facebook; nothing is fetched with your own Facebook account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Facebook does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Facebook endpoints

- [Facebook post search](https://okdata.online/apis/facebook/posts/search/): $0.075 per call · about 10 posts per page
- [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/): $0.075 per call
- [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/): $0.075 per call · about 3 posts per page
- [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/): $0.075 per call · about 10 comments per page
- [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/): $0.005 per call
- [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/): $0.005 per call · about 5 posts per page
- [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/): $0.005 per call · about 10 posts per page
- [Facebook post detail](https://okdata.online/apis/facebook/posts/get/): $0.005 per call
- [Facebook Page search](https://okdata.online/apis/facebook/pages/search/): $0.0035 per call · about 10 accounts per page
- [Facebook Marketplace search](https://okdata.online/apis/facebook/marketplace/items/search/): $0.0035 per call · about 20 products per page
- [Facebook Marketplace listing](https://okdata.online/apis/facebook/marketplace/items/get/): $0.0025 per call
- [Facebook event](https://okdata.online/apis/facebook/events/get/): $0.0025 per call
- [Facebook event search](https://okdata.online/apis/facebook/events/search/): $0.0025 per call · about 10 results per page
- [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/): $0.0035 per call · about 20 reviews per page
- [Facebook Answers page](https://okdata.online/apis/facebook/answers/get/): $0.005 per call
- [Facebook page videos](https://okdata.online/apis/facebook/pages/videos/list/): $0.005 per call · about 10 videos per page
