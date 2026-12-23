# Expedia 亿客行 API

> 旅行预订平台：酒店搜索（每晚价格、住客评分和折扣）、单个酒店的地址、分项评分和住客好评要点、住客评价，以及某地某日期的租车报价。

网页版：https://okdata.online/zh/apis/expedia/

4 个接口，每次 $0.0035。地区：海外。不需要Expedia 亿客行账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Expedia 酒店搜索](https://okdata.online/zh/apis/expedia/hotels/search/) | `expedia.search.hotels` | Place[] | $0.0035/次 · 每页约 24 条结果 |
| [Expedia 酒店详情](https://okdata.online/zh/apis/expedia/hotels/get/) | `expedia.get.hotel` | Place | $0.0035/次 |
| [Expedia 酒店评价](https://okdata.online/zh/apis/expedia/hotels/reviews/list/) | `expedia.list.hotel_reviews` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Expedia 租车搜索](https://okdata.online/zh/apis/expedia/car_rentals/search/) | `expedia.search.car_rentals` | Product[] | $0.0035/次 · 每页约 20 个商品 |

## 适合做什么

- 选品定价: `expedia.search.hotels`, `expedia.get.hotel`, `expedia.search.car_rentals`
- 竞品监控: `expedia.search.hotels`, `expedia.list.hotel_reviews`, `expedia.search.car_rentals`
- 口碑分析: `expedia.get.hotel`, `expedia.list.hotel_reviews`
