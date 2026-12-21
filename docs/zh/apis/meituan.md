# 美团 API

> 国内本地生活服务平台：店铺评分、团购和相册，各城市必吃榜和必玩榜，以及城市的行政区、商圈和各区域美食店数。

网页版：https://okdata.online/zh/apis/meituan/

9 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要美团账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [美团城市列表](https://okdata.online/zh/apis/meituan/cities/list/) | `meituan.list.cities` | SearchFilter[] | $0.009/次 · 每页约 1212 条结果 |
| [美团行政区和商圈](https://okdata.online/zh/apis/meituan/areas/list/) | `meituan.list.city_areas` | SearchFilter[] | $0.009/次 · 每页约 279 条结果 |
| [美团各区域美食店铺数](https://okdata.online/zh/apis/meituan/areas/food/list/) | `meituan.list.food_areas` | SearchFilter[] | $0.007/次 · 每页约 895 条结果 |
| [美团店铺详情](https://okdata.online/zh/apis/meituan/shops/get/) | `meituan.get.shop` | Place | $0.035/次 |
| [美团店铺相册](https://okdata.online/zh/apis/meituan/shops/photos/list/) | `meituan.list.shop_photos` | ImageResult[] | $0.035/次 · 每页约 72 条结果 |
| [美团必吃榜](https://okdata.online/zh/apis/meituan/must_eat/shops/list/) | `meituan.list.must_eat_shops` | Place[] | $0.06/次 · 每页约 85 条结果 |
| [美团必吃榜城市](https://okdata.online/zh/apis/meituan/must_eat/cities/list/) | `meituan.list.must_eat_cities` | SearchFilter[] | $0.007/次 · 每页约 264 条结果 |
| [美团必玩榜](https://okdata.online/zh/apis/meituan/must_play/places/list/) | `meituan.list.must_play_places` | Place[] | $0.06/次 · 每页约 56 条结果 |
| [美团必玩榜城市](https://okdata.online/zh/apis/meituan/must_play/cities/list/) | `meituan.list.must_play_cities` | SearchFilter[] | $0.007/次 · 每页约 230 条结果 |

## 适合做什么

- 热点研究: `meituan.list.cities`, `meituan.list.food_areas`, `meituan.list.must_eat_shops`, `meituan.list.must_eat_cities`, `meituan.list.must_play_places`, `meituan.list.must_play_cities`
- 竞品监控: `meituan.list.city_areas`, `meituan.list.food_areas`, `meituan.get.shop`, `meituan.list.shop_photos`, `meituan.list.must_eat_shops`, `meituan.list.must_play_places`
- 口碑分析: `meituan.get.shop`
- 内容调研: `meituan.list.shop_photos`
