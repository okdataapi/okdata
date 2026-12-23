# Booking.com room prices by night API

> A Booking.com property's room prices for a one-night stay from each check-in date between start_date (today by default) and end_date (7 nights on when left out, 30 at most): one row for each room and rate offered that night (a room can come with and without breakfast, or refundable or not), with the price in US dollars for 2 adults in 1 room, the price before a discount where shown, rooms left, and the bed, size, guests, meal plan and whether it can be cancelled free in ext. place_id is the property ID that booking.hotels.get answers with.

Canonical page: https://okdata.online/apis/booking/hotels/prices/list/

- **Endpoint**: `GET /v1/booking/list/room_prices`
- **ID**: `booking.list.room_prices`
- **Price**: $0.0035 per call · about 1200 results per page
- **Returns**: a page of about 1200 results (`data.items`, StayAvailability objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 1200 results. Collecting 1,000 results takes about 1 calls, $0.0035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The property's Booking.com link, https://www.booking.com/hotel/<country>/<name>.html. (e.g. `https://www.booking.com/hotel/jp/park-hyatt-tokyo.html`) |
| `start_date` | string | no |  | The first check-in date, YYYY-MM-DD; today when left out. (e.g. `2027-01-10`) |
| `end_date` | string | no |  | The last check-in date, YYYY-MM-DD, at most 29 days after start_date; 7 nights on when left out. (e.g. `2027-01-16`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [StayAvailability](https://okdata.online/docs/objects/stay_availability/).

| Field | Type | Description |
|---|---|---|
| `place_id` | string | The listing or property: Airbnb's listing ID, Booking.com's property ID, as airbnb.listings.get and booking.hotels.get give them. |
| `date` | string | The night, YYYY-MM-DD in the place's own time; on a rate list, the check-in day of a one-night stay. |
| `room` | string \| null | The room type the row prices, as the platform names it; null where a whole listing is booked (Airbnb). |
| `available` | boolean \| null | Whether the night can be booked. |
| `price` | number \| null | The price of the night, in currency; null where not shown. |
| `original_price` | number \| null | The price before a discount, where one is shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `rooms_left` | integer \| null | Rooms of this type left at this price, where shown. |
| `min_nights` | integer \| null | The shortest stay allowed from this night, in nights. |
| `max_nights` | integer \| null | The longest stay allowed from this night, in nights. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/booking/list/room_prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.booking.com/hotel/jp/park-hyatt-tokyo.html'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/booking/list/room_prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"},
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
const url = new URL('https://api.okdata.online/v1/booking/list/room_prices');
url.searchParams.set('url', "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html");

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
    "capability": "booking.list.room_prices",
    "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Booking.com room prices by night and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "place_id": "179810",
        "date": "2027-01-10",
        "room": "Deluxe Room with Two Double Beds",
        "available": true,
        "price": 1317.09,
        "original_price": null,
        "currency": "USD",
        "rooms_left": 9,
        "min_nights": null,
        "max_nights": null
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
    "capability": "booking.list.room_prices",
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

### How much does the Booking.com room prices by night API cost?

One call costs $0.0035 and returns one page of about 1200 results. Collecting 1,000 results takes about 1 calls, $0.0035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

### Do I need a Booking.com account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Booking.com; nothing is fetched with your own Booking.com account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Booking.com does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Booking.com endpoints

- [Booking.com hotel search](https://okdata.online/apis/booking/hotels/search/): $0.0035 per call · about 10 results per page
- [Booking.com hotel details](https://okdata.online/apis/booking/hotels/get/): $0.0035 per call
- [Booking.com guest reviews](https://okdata.online/apis/booking/hotels/reviews/list/): $0.0035 per call · about 20 reviews per page
