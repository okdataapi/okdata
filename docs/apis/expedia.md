# Expedia API

> The travel booking site: hotel search with nightly prices, guest ratings and discounts, one hotel's address, scores and what guests liked, its guest reviews, and rental car prices for a place and dates.

Canonical page: https://okdata.online/apis/expedia/

4 endpoints, $0.0035 per call. Region: Global. No Expedia login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Expedia hotel search](https://okdata.online/apis/expedia/hotels/search/) | `expedia.search.hotels` | Place[] | $0.0035 per call · about 24 results per page |
| [Expedia hotel details](https://okdata.online/apis/expedia/hotels/get/) | `expedia.get.hotel` | Place | $0.0035 per call |
| [Expedia hotel reviews](https://okdata.online/apis/expedia/hotels/reviews/list/) | `expedia.list.hotel_reviews` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Expedia car rental search](https://okdata.online/apis/expedia/car_rentals/search/) | `expedia.search.car_rentals` | Product[] | $0.0035 per call · about 20 products per page |

## Good for

- Product research: `expedia.search.hotels`, `expedia.get.hotel`, `expedia.search.car_rentals`
- Competitor monitoring: `expedia.search.hotels`, `expedia.list.hotel_reviews`, `expedia.search.car_rentals`
- Word of mouth: `expedia.get.hotel`, `expedia.list.hotel_reviews`
