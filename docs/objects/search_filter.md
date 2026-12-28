# SearchFilter

> One option of a platform's filters or pickers (a search filter, a city, a district, a date), with the ID to pass back.

Canonical page: https://okdata.online/docs/objects/search_filter/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass back: in the filters parameter, or in the parameter the endpoint names (such as city_id). |
| `label` | string | What the platform shows for it. |
| `group` | string \| null | The group it belongs to. |
| `parent` | string \| null | The option it sits under, such as a city's province. |
| `exclusive` | boolean \| null | Only one option of its group can be given at a time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a SearchFilter

- [1688 dropshipping filters](https://okdata.online/apis/alibaba_1688/dropship/filters/list/) (`alibaba_1688.list.dropship_filters`): $0.007 per call · about 34 results per page
- [1688 factory filters](https://okdata.online/apis/alibaba_1688/factories/filters/list/) (`alibaba_1688.list.factory_filters`): $0.007 per call · about 450 results per page
- [Maoyan cities](https://okdata.online/apis/maoyan/cities/list/) (`maoyan.list.cities`): $0.007 per call · about 1174 results per page
- [Maoyan show dates of a film](https://okdata.online/apis/maoyan/movies/dates/list/) (`maoyan.list.movie_show_dates`): $0.007 per call · about 14 results per page
- [Maoyan cinema filters for a film](https://okdata.online/apis/maoyan/movies/cinemas/filters/list/) (`maoyan.list.movie_cinema_filters`): $0.007 per call · about 566 results per page
- [Maoyan cinema filters](https://okdata.online/apis/maoyan/cinemas/filters/list/) (`maoyan.list.cinema_filters`): $0.007 per call · about 589 results per page
- [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/) (`dianping.list.must_eat_cities`): $0.007 per call · about 264 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/) (`dianping.list.must_play_cities`): $0.007 per call · about 230 results per page
- [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/) (`dianping.list.must_stay_cities`): $0.007 per call · about 33 results per page
- [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/) (`dianping.list.ranking_areas`): $0.007 per call · about 10 results per page
- [Meituan cities](https://okdata.online/apis/meituan/cities/list/) (`meituan.list.cities`): $0.009 per call · about 1212 results per page
- [Meituan districts and business areas](https://okdata.online/apis/meituan/areas/list/) (`meituan.list.city_areas`): $0.009 per call · about 279 results per page
- [Meituan food shops by area](https://okdata.online/apis/meituan/areas/food/list/) (`meituan.list.food_areas`): $0.007 per call · about 895 results per page
- [Meituan Must-Eat List cities](https://okdata.online/apis/meituan/must_eat/cities/list/) (`meituan.list.must_eat_cities`): $0.007 per call · about 264 results per page
- [Meituan Must-Play List cities](https://okdata.online/apis/meituan/must_play/cities/list/) (`meituan.list.must_play_cities`): $0.007 per call · about 230 results per page
- [Trendyol search filters](https://okdata.online/apis/trendyol/filters/list/) (`trendyol.list.search_filters`): $0.007 per call · about 200 results per page
- [Craigslist city sites](https://okdata.online/apis/craigslist/areas/list/) (`craigslist.list.areas`): $0.0025 per call · about 707 results per page
- [Craigslist categories](https://okdata.online/apis/craigslist/categories/list/) (`craigslist.list.categories`): $0.0025 per call · about 178 results per page
- [Shopee shop categories](https://okdata.online/apis/shopee/shops/categories/list/) (`shopee.list.shop_categories`): $0.075 per call · about 50 results per page
- [Douyu live categories](https://okdata.online/apis/douyu/categories/list/) (`douyu.list.categories`): $0.007 per call · about 100 results per page
- [Fanqie Novel chart categories](https://okdata.online/apis/fanqie/categories/list/) (`fanqie.list.categories`): $0.007 per call · about 40 results per page
- [Weibo's video channels](https://okdata.online/apis/weibo/videos/channels/list/) (`weibo.list.video_channels`): $0.007 per call · about 95 results per page
- [Agoda city search](https://okdata.online/apis/agoda/cities/search/) (`agoda.search.cities`): $0.0025 per call · about 20 results per page
