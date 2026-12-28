# 高德地图 API

> 国内主流地图 App 之一：按城市或坐标周边、按关键词搜商户和地点，带评分、点评数、人均消费、营业时间、看过和去过的人数、点得最多的菜或服务、来过的人提得最多的特点和图片。

网页版：https://okdata.online/zh/apis/amap/

2 个接口，每次 $0.12。地区：中国大陆。不需要高德地图账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [高德地图地点搜索](https://okdata.online/zh/apis/amap/places/search/) | `amap.search.places` | Place[] | $0.12/次 · 每页约 20 条结果 |
| [高德地图周边搜索](https://okdata.online/zh/apis/amap/places/search_nearby/) | `amap.search.nearby_places` | Place[] | $0.12/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `amap.search.places`, `amap.search.nearby_places`
- 选品定价: `amap.search.places`, `amap.search.nearby_places`
