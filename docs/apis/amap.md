# Amap (高德地图) API

> One of China's main map apps: shops and places by keyword in a city or around a point, with the rating, reviews, spend per person, opening hours, how many people viewed and visited them, the dishes or services ordered most, what visitors mention and photos.

Canonical page: https://okdata.online/apis/amap/

2 endpoints, $0.12 per call. Region: Mainland China. No Amap (高德地图) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Amap place search](https://okdata.online/apis/amap/places/search/) | `amap.search.places` | Place[] | $0.12 per call · about 20 results per page |
| [Amap nearby place search](https://okdata.online/apis/amap/places/search_nearby/) | `amap.search.nearby_places` | Place[] | $0.12 per call · about 20 results per page |

## Good for

- Competitor monitoring: `amap.search.places`, `amap.search.nearby_places`
- Product research: `amap.search.places`, `amap.search.nearby_places`
