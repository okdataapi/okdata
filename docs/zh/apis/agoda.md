# Agoda 安可达 API

> 亚洲主流的旅行预订平台：按地名查 Agoda 城市 ID，按城市和日期搜酒店（每晚税前和含税价、住客评分、星级和片区），以及酒店的住客评价（含入住日期、出行类型和酒店回复）。不含评价人。

网页版：https://okdata.online/zh/apis/agoda/

3 个接口，每次 $0.0025。地区：海外。不需要Agoda 安可达账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Agoda 城市搜索](https://okdata.online/zh/apis/agoda/cities/search/) | `agoda.search.cities` | SearchFilter[] | $0.0025/次 · 每页约 20 条结果 |
| [Agoda 酒店搜索](https://okdata.online/zh/apis/agoda/hotels/search/) | `agoda.search.hotels` | Place[] | $0.0025/次 · 每页约 20 条结果 |
| [Agoda 酒店评价](https://okdata.online/zh/apis/agoda/hotels/reviews/list/) | `agoda.list.hotel_reviews` | Review[] | $0.0025/次 · 每页约 20 条评价 |

## 适合做什么

- 竞品监控: `agoda.search.cities`, `agoda.search.hotels`, `agoda.list.hotel_reviews`
- 选品定价: `agoda.search.hotels`
- 口碑分析: `agoda.list.hotel_reviews`
