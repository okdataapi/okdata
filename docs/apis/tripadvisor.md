# Tripadvisor API

> Hotels, restaurants and attractions worldwide: ratings, city rankings, details and travellers' reviews.

Canonical page: https://okdata.online/apis/tripadvisor/

3 endpoints, $0.0035 per call. Region: Global. No Tripadvisor login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Tripadvisor search](https://okdata.online/apis/tripadvisor/places/search/) | `tripadvisor.places.search` | Place[] | $0.0035 per call · about 10 results per page |
| [Tripadvisor place details](https://okdata.online/apis/tripadvisor/places/get/) | `tripadvisor.places.get` | Place | $0.0035 per call |
| [Tripadvisor reviews](https://okdata.online/apis/tripadvisor/places/reviews/list/) | `tripadvisor.places.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |

## Good for

- Competitor monitoring: `tripadvisor.places.search`, `tripadvisor.places.get`, `tripadvisor.places.reviews.list`
- Word of mouth: `tripadvisor.places.search`, `tripadvisor.places.reviews.list`
