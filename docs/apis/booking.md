# Booking.com API

> Hotels and stays worldwide: search by city, property details with guest scores by category, and guests' reviews.

Canonical page: https://okdata.online/apis/booking/

3 endpoints, $0.0035 per call. Region: Global. No Booking.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Booking.com hotel search](https://okdata.online/apis/booking/hotels/search/) | `booking.hotels.search` | Place[] | $0.0035 per call · about 10 results per page |
| [Booking.com hotel details](https://okdata.online/apis/booking/hotels/get/) | `booking.hotels.get` | Place | $0.0035 per call |
| [Booking.com guest reviews](https://okdata.online/apis/booking/hotels/reviews/list/) | `booking.hotels.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |

## Good for

- Competitor monitoring: `booking.hotels.search`, `booking.hotels.get`, `booking.hotels.reviews.list`
- Word of mouth: `booking.hotels.search`, `booking.hotels.reviews.list`
