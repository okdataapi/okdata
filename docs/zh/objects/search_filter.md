# SearchFilter

> 平台筛选或选择列表里的一个选项（搜索筛选项、城市、区域、日期等），带传回去用的 ID。

网页版：https://okdata.online/zh/docs/objects/search_filter/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 传回去用的值：放进 filters 参数，或接口说明里写明的参数（如 city_id）。 |
| `label` | string | 平台上显示的名称。 |
| `group` | string \| null | 所属分组。 |
| `parent` | string \| null | 上一级选项，比如城市所在的省。 |
| `exclusive` | boolean \| null | 同一分组一次只能选一个。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 SearchFilter 的接口

- [1688 一件代发筛选项](https://okdata.online/zh/apis/alibaba_1688/dropship/filters/list/) (`alibaba_1688.list.dropship_filters`): $0.007/次 · 每页约 34 条结果
- [1688 找工厂筛选项](https://okdata.online/zh/apis/alibaba_1688/factories/filters/list/) (`alibaba_1688.list.factory_filters`): $0.007/次 · 每页约 450 条结果
- [猫眼城市列表](https://okdata.online/zh/apis/maoyan/cities/list/) (`maoyan.list.cities`): $0.007/次 · 每页约 1174 条结果
- [猫眼影片排片日期](https://okdata.online/zh/apis/maoyan/movies/dates/list/) (`maoyan.list.movie_show_dates`): $0.007/次 · 每页约 14 条结果
- [猫眼影片影院筛选项](https://okdata.online/zh/apis/maoyan/movies/cinemas/filters/list/) (`maoyan.list.movie_cinema_filters`): $0.007/次 · 每页约 566 条结果
- [猫眼影院筛选项](https://okdata.online/zh/apis/maoyan/cinemas/filters/list/) (`maoyan.list.cinema_filters`): $0.007/次 · 每页约 589 条结果
- [大众点评必吃榜城市](https://okdata.online/zh/apis/dianping/must_eat/cities/list/) (`dianping.list.must_eat_cities`): $0.007/次 · 每页约 264 条结果
- [大众点评必玩榜城市](https://okdata.online/zh/apis/dianping/must_play/cities/list/) (`dianping.list.must_play_cities`): $0.007/次 · 每页约 230 条结果
- [大众点评必住榜城市](https://okdata.online/zh/apis/dianping/must_stay/cities/list/) (`dianping.list.must_stay_cities`): $0.007/次 · 每页约 33 条结果
- [大众点评热门榜分区](https://okdata.online/zh/apis/dianping/rankings/areas/list/) (`dianping.list.ranking_areas`): $0.007/次 · 每页约 10 条结果
- [美团城市列表](https://okdata.online/zh/apis/meituan/cities/list/) (`meituan.list.cities`): $0.009/次 · 每页约 1212 条结果
- [美团行政区和商圈](https://okdata.online/zh/apis/meituan/areas/list/) (`meituan.list.city_areas`): $0.009/次 · 每页约 279 条结果
- [美团各区域美食店铺数](https://okdata.online/zh/apis/meituan/areas/food/list/) (`meituan.list.food_areas`): $0.007/次 · 每页约 895 条结果
- [美团必吃榜城市](https://okdata.online/zh/apis/meituan/must_eat/cities/list/) (`meituan.list.must_eat_cities`): $0.007/次 · 每页约 264 条结果
- [美团必玩榜城市](https://okdata.online/zh/apis/meituan/must_play/cities/list/) (`meituan.list.must_play_cities`): $0.007/次 · 每页约 230 条结果
- [Trendyol 搜索筛选项](https://okdata.online/zh/apis/trendyol/filters/list/) (`trendyol.list.search_filters`): $0.007/次 · 每页约 200 条结果
- [Craigslist 城市站点](https://okdata.online/zh/apis/craigslist/areas/list/) (`craigslist.list.areas`): $0.0025/次 · 每页约 707 条结果
- [Craigslist 类目](https://okdata.online/zh/apis/craigslist/categories/list/) (`craigslist.list.categories`): $0.0025/次 · 每页约 178 条结果
- [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/) (`shopee.list.shop_categories`): $0.075/次 · 每页约 50 条结果
- [斗鱼直播分区](https://okdata.online/zh/apis/douyu/categories/list/) (`douyu.list.categories`): $0.007/次 · 每页约 100 条结果
- [番茄小说榜单分类](https://okdata.online/zh/apis/fanqie/categories/list/) (`fanqie.list.categories`): $0.007/次 · 每页约 40 条结果
- [微博视频频道](https://okdata.online/zh/apis/weibo/videos/channels/list/) (`weibo.list.video_channels`): $0.007/次 · 每页约 95 条结果
- [Agoda 城市搜索](https://okdata.online/zh/apis/agoda/cities/search/) (`agoda.search.cities`): $0.0025/次 · 每页约 20 条结果
