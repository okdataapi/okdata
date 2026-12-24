# Popular Eventbrite organizers in a city API

> The organizers Eventbrite shows as popular in one city, about 8 in one answer: rank, name, followers, logo and the organizer's page. eventbrite.get.organizer and eventbrite.list.organizer_events take the ID.

Canonical page: https://okdata.online/apis/eventbrite/organizers/trending/

- **Endpoint**: `GET /v1/eventbrite/trending/organizers`
- **ID**: `eventbrite.trending.organizers`
- **Price**: $0.035 per call · about 8 accounts per page
- **Returns**: a page of about 8 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Creator discovery

## Price

One call costs $0.035 and returns one page of about 8 accounts. Collecting 1,000 accounts takes about 125 calls, $4.375 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `city` | string | yes |  | The city as Eventbrite writes it in its links, such as ny--new-york, ca--san-francisco or united-kingdom--london (eventbrite.com/d/<city>/events/), or that link. (e.g. `ny--new-york`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Account](https://okdata.online/docs/objects/account/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/eventbrite/trending/organizers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=ny--new-york'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/eventbrite/trending/organizers",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city": "ny--new-york"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/eventbrite/trending/organizers');
url.searchParams.set('city', "ny--new-york");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "eventbrite.trending.organizers",
    "city": "ny--new-york"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Popular Eventbrite organizers in a city and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "30058840000",
        "url": "https://www.eventbrite.com/o/trail-kit-events-30058840000",
        "username": null,
        "name": "Trail Kit Events",
        "bio": "Guided night hikes and gear workshops around New York.",
        "avatar_url": null,
        "verified": false,
        "followers": 1200,
        "following": null,
        "posts": 86,
        "likes": null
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
    "capability": "eventbrite.trending.organizers",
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

### How much does the Popular Eventbrite organizers in a city API cost?

One call costs $0.035 and returns one page of about 8 accounts. Collecting 1,000 accounts takes about 125 calls, $4.375 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a Eventbrite account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Eventbrite; nothing is fetched with your own Eventbrite account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Eventbrite does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Eventbrite endpoints

- [Eventbrite organizer profile](https://okdata.online/apis/eventbrite/organizers/get/): $0.005 per call
- [An Eventbrite organizer's events](https://okdata.online/apis/eventbrite/organizers/events/list/): $0.0035 per call · about 50 results per page
