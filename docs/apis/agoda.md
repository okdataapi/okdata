# Agoda API

> A leading travel booking site in Asia: Agoda's city IDs for a place name, hotels in a city for given dates with the price a night before and after tax, guest rating, star class and area, and a hotel's guest reviews with the stay, the kind of trip and the hotel's reply. Reviewers are not named.

Canonical page: https://okdata.online/apis/agoda/

3 endpoints, $0.0025 per call. Region: Global. No Agoda login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Agoda city search](https://okdata.online/apis/agoda/cities/search/) | `agoda.search.cities` | SearchFilter[] | $0.0025 per call · about 20 results per page |
| [Agoda hotel search](https://okdata.online/apis/agoda/hotels/search/) | `agoda.search.hotels` | Place[] | $0.0025 per call · about 20 results per page |
| [Agoda hotel reviews](https://okdata.online/apis/agoda/hotels/reviews/list/) | `agoda.list.hotel_reviews` | Review[] | $0.0025 per call · about 20 reviews per page |

## Good for

- Competitor monitoring: `agoda.search.cities`, `agoda.search.hotels`, `agoda.list.hotel_reviews`
- Product research: `agoda.search.hotels`
- Word of mouth: `agoda.list.hotel_reviews`
