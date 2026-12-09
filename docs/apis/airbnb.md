# Airbnb API

> Short-term stays worldwide: listing details with rating, capacity and amenities, and guests' reviews. No host or guest details.

Canonical page: https://okdata.online/apis/airbnb/

3 endpoints, $0.003 per call. Region: Global. No Airbnb login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Airbnb listing search](https://okdata.online/apis/airbnb/listings/search/) | `airbnb.listings.search` | Place[] | $0.003 per call · about 20 results per page |
| [Airbnb listing details](https://okdata.online/apis/airbnb/listings/get/) | `airbnb.listings.get` | Place | $0.003 per call |
| [Airbnb guest reviews](https://okdata.online/apis/airbnb/listings/reviews/list/) | `airbnb.listings.reviews.list` | Review[] | $0.003 per call · about 20 reviews per page |

## Good for

- Competitor monitoring: `airbnb.listings.search`, `airbnb.listings.get`, `airbnb.listings.reviews.list`
- Word of mouth: `airbnb.listings.search`, `airbnb.listings.reviews.list`
