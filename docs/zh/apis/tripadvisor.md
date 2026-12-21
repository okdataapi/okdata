# Tripadvisor 猫途鹰 API

> 全球的酒店、餐厅和景点：评分、城市排名、详情和旅客评论。

网页版：https://okdata.online/zh/apis/tripadvisor/

3 个接口，每次 $0.0035。地区：海外。不需要Tripadvisor 猫途鹰账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Tripadvisor 搜索](https://okdata.online/zh/apis/tripadvisor/places/search/) | `tripadvisor.places.search` | Place[] | $0.0035/次 · 每页约 10 条结果 |
| [Tripadvisor 详情](https://okdata.online/zh/apis/tripadvisor/places/get/) | `tripadvisor.places.get` | Place | $0.0035/次 |
| [Tripadvisor 评论](https://okdata.online/zh/apis/tripadvisor/places/reviews/list/) | `tripadvisor.places.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |

## 适合做什么

- 竞品监控: `tripadvisor.places.search`, `tripadvisor.places.get`, `tripadvisor.places.reviews.list`
- 口碑分析: `tripadvisor.places.search`, `tripadvisor.places.reviews.list`
