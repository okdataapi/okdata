# Place

> A business or place on a map or review site (Google Maps, Yelp, Tripadvisor): name, category, address, phone, website, rating, opening hours and location. The public listing only.

Canonical page: https://okdata.online/docs/objects/place/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The place's ID on its platform (Google's place ID on Google Maps). |
| `name` | string | Business name. |
| `url` | string \| null | The place on its platform. |
| `category` | string \| null | The main category, in the platform's words. |
| `categories` | string[] \| null | All its categories. |
| `address` | string \| null | Street address. |
| `phone` | string \| null | The business's phone number. |
| `website` | string \| null | The business's website. |
| `rating` | number \| null | Average stars, 1 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `price_level` | string \| null | "$$" and the like, where the platform shows a price level. |
| `latitude` | number \| null | Latitude. |
| `longitude` | number \| null | Longitude. |
| `hours` | object \| null | Opening hours by weekday, as Google prints them. |
| `open_state` | string \| null | Open or closed now, as Google says it at fetch time. |
| `description` | string \| null | The platform's short description of the place. |
| `thumbnail_url` | string \| null | Photo. |
| `rank` | integer \| null | Place in the results, from 1. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Place

- [Google Maps place search](https://okdata.online/apis/google/maps/places/search/) (`google.maps.places.search`): $0.005 per call · about 20 results per page
- [Yelp business search](https://okdata.online/apis/yelp/places/search/) (`yelp.places.search`): $0.003 per call · about 10 results per page
- [Yelp business details](https://okdata.online/apis/yelp/places/get/) (`yelp.places.get`): $0.003 per call
- [Tripadvisor search](https://okdata.online/apis/tripadvisor/places/search/) (`tripadvisor.places.search`): $0.003 per call · about 10 results per page
- [Tripadvisor place details](https://okdata.online/apis/tripadvisor/places/get/) (`tripadvisor.places.get`): $0.003 per call
- [Booking.com hotel search](https://okdata.online/apis/booking/hotels/search/) (`booking.hotels.search`): $0.003 per call · about 10 results per page
- [Booking.com hotel details](https://okdata.online/apis/booking/hotels/get/) (`booking.hotels.get`): $0.003 per call
- [Airbnb listing search](https://okdata.online/apis/airbnb/listings/search/) (`airbnb.listings.search`): $0.003 per call · about 20 results per page
- [Airbnb listing details](https://okdata.online/apis/airbnb/listings/get/) (`airbnb.listings.get`): $0.003 per call
- [Google Maps place detail](https://okdata.online/apis/google/maps/places/get/) (`google.maps.places.get`): $0.003 per call
