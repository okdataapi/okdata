# Yelp API

> 美国等地的本地商家：按关键词和城市搜索，评分、价位和顾客评论。

网页版：https://okdata.online/zh/apis/yelp/

3 个接口，每次 $0.003。地区：海外。不需要Yelp账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Yelp 商家搜索](https://okdata.online/zh/apis/yelp/places/search/) | `yelp.places.search` | Place[] | $0.003/次 · 每页约 10 条结果 |
| [Yelp 商家详情](https://okdata.online/zh/apis/yelp/places/get/) | `yelp.places.get` | Place | $0.003/次 |
| [Yelp 评论](https://okdata.online/zh/apis/yelp/places/reviews/list/) | `yelp.places.reviews.list` | Review[] | $0.003/次 · 每页约 10 条评价 |

## 适合做什么

- 竞品监控: `yelp.places.search`, `yelp.places.get`, `yelp.places.reviews.list`
- 口碑分析: `yelp.places.search`, `yelp.places.reviews.list`
