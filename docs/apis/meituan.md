# Meituan (美团) API

> China's local services app: shop pages with ratings, deals and photo albums, the Must-Eat and Must-Play lists by city, and each city's districts, business areas and food shop counts.

Canonical page: https://okdata.online/apis/meituan/

9 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Meituan (美团) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Meituan cities](https://okdata.online/apis/meituan/cities/list/) | `meituan.list.cities` | SearchFilter[] | $0.009 per call · about 1212 results per page |
| [Meituan districts and business areas](https://okdata.online/apis/meituan/areas/list/) | `meituan.list.city_areas` | SearchFilter[] | $0.009 per call · about 279 results per page |
| [Meituan food shops by area](https://okdata.online/apis/meituan/areas/food/list/) | `meituan.list.food_areas` | SearchFilter[] | $0.007 per call · about 895 results per page |
| [Meituan shop details](https://okdata.online/apis/meituan/shops/get/) | `meituan.get.shop` | Place | $0.035 per call |
| [Meituan shop photos](https://okdata.online/apis/meituan/shops/photos/list/) | `meituan.list.shop_photos` | ImageResult[] | $0.035 per call · about 72 results per page |
| [Meituan Must-Eat List](https://okdata.online/apis/meituan/must_eat/shops/list/) | `meituan.list.must_eat_shops` | Place[] | $0.06 per call · about 85 results per page |
| [Meituan Must-Eat List cities](https://okdata.online/apis/meituan/must_eat/cities/list/) | `meituan.list.must_eat_cities` | SearchFilter[] | $0.007 per call · about 264 results per page |
| [Meituan Must-Play List](https://okdata.online/apis/meituan/must_play/places/list/) | `meituan.list.must_play_places` | Place[] | $0.06 per call · about 56 results per page |
| [Meituan Must-Play List cities](https://okdata.online/apis/meituan/must_play/cities/list/) | `meituan.list.must_play_cities` | SearchFilter[] | $0.007 per call · about 230 results per page |

## Good for

- Trend research: `meituan.list.cities`, `meituan.list.food_areas`, `meituan.list.must_eat_shops`, `meituan.list.must_eat_cities`, `meituan.list.must_play_places`, `meituan.list.must_play_cities`
- Competitor monitoring: `meituan.list.city_areas`, `meituan.list.food_areas`, `meituan.get.shop`, `meituan.list.shop_photos`, `meituan.list.must_eat_shops`, `meituan.list.must_play_places`
- Word of mouth: `meituan.get.shop`
- Content research: `meituan.list.shop_photos`
