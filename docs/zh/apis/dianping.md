# 大众点评 API

> 国内本地生活点评平台：店铺评分和人均消费，各城市必吃榜、必玩榜、必住榜，热门榜和探店笔记。

网页版：https://okdata.online/zh/apis/dianping/

11 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要大众点评账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [大众点评店铺详情](https://okdata.online/zh/apis/dianping/shops/get/) | `dianping.get.shop` | Place | $0.007/次 |
| [大众点评按店名找店铺](https://okdata.online/zh/apis/dianping/shops/search/) | `dianping.search.shops` | Place[] | $0.06/次 · 每页约 5 条结果 |
| [大众点评探店笔记](https://okdata.online/zh/apis/dianping/notes/get/) | `dianping.get.note` | Post | $0.035/次 |
| [大众点评必吃榜](https://okdata.online/zh/apis/dianping/must_eat/shops/list/) | `dianping.list.must_eat_shops` | Place[] | $0.06/次 · 每页约 157 条结果 |
| [大众点评必吃榜城市](https://okdata.online/zh/apis/dianping/must_eat/cities/list/) | `dianping.list.must_eat_cities` | SearchFilter[] | $0.007/次 · 每页约 264 条结果 |
| [大众点评必玩榜](https://okdata.online/zh/apis/dianping/must_play/places/list/) | `dianping.list.must_play_places` | Place[] | $0.06/次 · 每页约 101 条结果 |
| [大众点评必玩榜城市](https://okdata.online/zh/apis/dianping/must_play/cities/list/) | `dianping.list.must_play_cities` | SearchFilter[] | $0.007/次 · 每页约 230 条结果 |
| [大众点评必住榜](https://okdata.online/zh/apis/dianping/must_stay/hotels/list/) | `dianping.list.must_stay_hotels` | Place[] | $0.06/次 · 每页约 47 条结果 |
| [大众点评必住榜城市](https://okdata.online/zh/apis/dianping/must_stay/cities/list/) | `dianping.list.must_stay_cities` | SearchFilter[] | $0.007/次 · 每页约 33 条结果 |
| [大众点评热门榜](https://okdata.online/zh/apis/dianping/rankings/shops/list/) | `dianping.list.ranking_shops` | Place[] | $0.06/次 · 每页约 18 条结果 |
| [大众点评热门榜分区](https://okdata.online/zh/apis/dianping/rankings/areas/list/) | `dianping.list.ranking_areas` | SearchFilter[] | $0.007/次 · 每页约 10 条结果 |

## 适合做什么

- 竞品监控: `dianping.get.shop`, `dianping.search.shops`, `dianping.list.must_eat_shops`, `dianping.list.must_play_places`, `dianping.list.must_stay_hotels`, `dianping.list.ranking_shops`, `dianping.list.ranking_areas`
- 口碑分析: `dianping.get.shop`, `dianping.search.shops`, `dianping.get.note`
- 内容调研: `dianping.get.note`
- 热点研究: `dianping.list.must_eat_shops`, `dianping.list.must_eat_cities`, `dianping.list.must_play_places`, `dianping.list.must_play_cities`, `dianping.list.must_stay_cities`, `dianping.list.ranking_shops`
