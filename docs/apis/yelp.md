# Yelp API

> Local businesses in the US and beyond: search by keyword and city, ratings, price level and customers' reviews.

Canonical page: https://okdata.online/apis/yelp/

2 endpoints, $0.0035 per call. Region: Global. No Yelp login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Yelp business search](https://okdata.online/apis/yelp/places/search/) | `yelp.places.search` | Place[] | $0.0035 per call · about 10 results per page |
| [Yelp reviews](https://okdata.online/apis/yelp/places/reviews/list/) | `yelp.places.reviews.list` | Review[] | $0.0035 per call · about 10 reviews per page |

## Good for

- Competitor monitoring: `yelp.places.search`, `yelp.places.reviews.list`
- Word of mouth: `yelp.places.search`, `yelp.places.reviews.list`
