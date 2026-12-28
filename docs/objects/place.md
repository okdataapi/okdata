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

- [Google Maps place search](https://okdata.online/apis/google/maps/places/search/) (`google.maps.places.search`): $0.007 per call · about 20 results per page
- [Yelp business search](https://okdata.online/apis/yelp/places/search/) (`yelp.places.search`): $0.0035 per call · about 10 results per page
- [Tripadvisor search](https://okdata.online/apis/tripadvisor/places/search/) (`tripadvisor.places.search`): $0.0035 per call · about 10 results per page
- [Tripadvisor place details](https://okdata.online/apis/tripadvisor/places/get/) (`tripadvisor.places.get`): $0.0035 per call
- [Booking.com hotel search](https://okdata.online/apis/booking/hotels/search/) (`booking.hotels.search`): $0.0035 per call · about 10 results per page
- [Booking.com hotel details](https://okdata.online/apis/booking/hotels/get/) (`booking.hotels.get`): $0.0035 per call
- [Airbnb listing details](https://okdata.online/apis/airbnb/listings/get/) (`airbnb.listings.get`): $0.0035 per call
- [Google Maps place detail](https://okdata.online/apis/google/maps/places/get/) (`google.maps.places.get`): $0.0035 per call
- [Instagram place detail](https://okdata.online/apis/instagram/locations/get/) (`instagram.get.location`): $0.0025 per call
- [Maoyan cinemas showing a film](https://okdata.online/apis/maoyan/movies/cinemas/list/) (`maoyan.list.movie_cinemas`): $0.06 per call · about 100 results per page
- [Maoyan cinemas in a city](https://okdata.online/apis/maoyan/cinemas/list/) (`maoyan.list.cinemas`): $0.06 per call · about 100 results per page
- [Maoyan cinema showtimes and prices](https://okdata.online/apis/maoyan/cinemas/get/) (`maoyan.get.cinema`): $0.035 per call
- [Dianping shop details](https://okdata.online/apis/dianping/shops/get/) (`dianping.get.shop`): $0.007 per call
- [Dianping shop search by name](https://okdata.online/apis/dianping/shops/search/) (`dianping.search.shops`): $0.06 per call · about 5 results per page
- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/) (`dianping.list.must_eat_shops`): $0.06 per call · about 157 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/) (`dianping.list.must_play_places`): $0.06 per call · about 101 results per page
- [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/) (`dianping.list.must_stay_hotels`): $0.06 per call · about 47 results per page
- [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/) (`dianping.list.ranking_shops`): $0.06 per call · about 18 results per page
- [Meituan shop details](https://okdata.online/apis/meituan/shops/get/) (`meituan.get.shop`): $0.035 per call
- [Meituan Must-Eat List](https://okdata.online/apis/meituan/must_eat/shops/list/) (`meituan.list.must_eat_shops`): $0.06 per call · about 85 results per page
- [Meituan Must-Play List](https://okdata.online/apis/meituan/must_play/places/list/) (`meituan.list.must_play_places`): $0.06 per call · about 56 results per page
- [Instagram cities in a country](https://okdata.online/apis/instagram/cities/list/) (`instagram.list.cities`): $0.0025 per call · about 96 results per page
- [Instagram places in a city](https://okdata.online/apis/instagram/cities/locations/list/) (`instagram.list.city_locations`): $0.0025 per call · about 96 results per page
- [Instagram places nearby](https://okdata.online/apis/instagram/locations/related/) (`instagram.related.locations`): $0.0025 per call · about 20 results per page
- [Instagram place search](https://okdata.online/apis/instagram/locations/search/) (`instagram.search.locations`): $0.005 per call · about 30 results per page
- [TikTok place search](https://okdata.online/apis/tiktok/places/search/) (`tiktok.search.places`): $0.0025 per call · about 20 results per page
- [Expedia hotel search](https://okdata.online/apis/expedia/hotels/search/) (`expedia.search.hotels`): $0.0035 per call · about 24 results per page
- [Expedia hotel details](https://okdata.online/apis/expedia/hotels/get/) (`expedia.get.hotel`): $0.0035 per call
- [Baidu Maps place search](https://okdata.online/apis/baidu/maps/places/search/) (`baidu.search.map_places`): $0.012 per call · about 10 results per page
- [Baidu Maps place details](https://okdata.online/apis/baidu/maps/places/get/) (`baidu.get.map_place`): $0.022 per call
- [Agoda hotel search](https://okdata.online/apis/agoda/hotels/search/) (`agoda.search.hotels`): $0.0025 per call · about 20 results per page
- [Amap place search](https://okdata.online/apis/amap/places/search/) (`amap.search.places`): $0.12 per call · about 20 results per page
- [Amap nearby place search](https://okdata.online/apis/amap/places/search_nearby/) (`amap.search.nearby_places`): $0.12 per call · about 20 results per page
