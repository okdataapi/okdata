# An Eventbrite organizer's events API

> Up to 50 events on an Eventbrite organizer's page, in one answer: name, start (starts_at in UTC, with the local date, time and time zone in ext), venue name, online or not, canceled or not, sold out, free, whether tickets are left and the sales status, the organizer (host) and the cover picture. End times and prices are not given.

Canonical page: https://okdata.online/apis/eventbrite/organizers/events/list/

- **Endpoint**: `GET /v1/eventbrite/list/organizer_events`
- **ID**: `eventbrite.list.organizer_events`
- **Price**: $0.0035 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, Event objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.0035 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The organizer's ID, such as 30058841244 (the number at the end of its eventbrite.com/o/ link, and host.id on event rows), or the link itself. (e.g. `30058841244`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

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
curl -G "https://api.okdata.online/v1/eventbrite/list/organizer_events" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=30058841244'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/eventbrite/list/organizer_events",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "30058841244"},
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
const url = new URL('https://api.okdata.online/v1/eventbrite/list/organizer_events');
url.searchParams.set('id', "30058841244");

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
    "capability": "eventbrite.list.organizer_events",
    "id": "30058841244"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use An Eventbrite organizer's events and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2004900000001",
        "url": "https://www.eventbrite.com/e/trail-kit-night-hike-tickets-2004900000001",
        "name": "Trail Kit night hike",
        "description": null,
        "starts_at": "2027-02-21T00:00:00Z",
        "ends_at": null,
        "place_name": "Bear Mountain State Park",
        "address": null,
        "city": null,
        "online": false,
        "canceled": false,
        "host": {
          "id": "30058840000",
          "username": null,
          "name": "Trail Kit Events",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "going": null,
        "interested": null,
        "responded": null,
        "image_url": "https://img.evbuc.com/example/trail-kit-night-hike.jpg"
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
    "capability": "eventbrite.list.organizer_events",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the An Eventbrite organizer's events API cost?

One call costs $0.0035 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Eventbrite account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Eventbrite; nothing is fetched with your own Eventbrite account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Eventbrite does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Eventbrite endpoints

- [Popular Eventbrite organizers in a city](https://okdata.online/apis/eventbrite/organizers/trending/): $0.035 per call · about 8 accounts per page
- [Eventbrite organizer profile](https://okdata.online/apis/eventbrite/organizers/get/): $0.005 per call
