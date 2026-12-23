# Airbnb API

> Short-term stays worldwide: listing details with rating, capacity and amenities, and guests' reviews. No host or guest details.

Canonical page: https://okdata.online/apis/airbnb/

3 endpoints, $0.0035 per call. Region: Global. No Airbnb login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Airbnb listing details](https://okdata.online/apis/airbnb/listings/get/) | `airbnb.listings.get` | Place | $0.0035 per call |
| [Airbnb guest reviews](https://okdata.online/apis/airbnb/listings/reviews/list/) | `airbnb.listings.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Airbnb listing calendar](https://okdata.online/apis/airbnb/listings/calendar/list/) | `airbnb.list.listing_calendar` | StayAvailability[] | $0.0035 per call · about 366 results per page |

## Good for

- Competitor monitoring: `airbnb.listings.get`, `airbnb.listings.reviews.list`, `airbnb.list.listing_calendar`
- Word of mouth: `airbnb.listings.reviews.list`
- Trend research: `airbnb.list.listing_calendar`
