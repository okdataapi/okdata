# StayAvailability

> One night at a place to stay, from its calendar or its room rates: whether it can be booked, the shortest and longest stay allowed, and the room, price and rooms left where shown.

Canonical page: https://okdata.online/docs/objects/stay_availability/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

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

## Endpoints that return a StayAvailability

- [Airbnb listing calendar](https://okdata.online/apis/airbnb/listings/calendar/list/) (`airbnb.list.listing_calendar`): $0.0035 per call · about 366 results per page
- [Booking.com room prices by night](https://okdata.online/apis/booking/hotels/prices/list/) (`booking.list.room_prices`): $0.0035 per call · about 1200 results per page
