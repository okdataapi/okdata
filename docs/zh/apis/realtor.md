# Realtor.com API

> 美国房源：按邮编或城市找在售、已售和出租的房子，以及单套房子的详情：价格、卧室和卫生间、面积、建成年份和成交日期。不含经纪人联系方式。

网页版：https://okdata.online/zh/apis/realtor/

2 个接口，每次 $0.0035。地区：海外。不需要Realtor.com账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Realtor.com 房源搜索](https://okdata.online/zh/apis/realtor/properties/search/) | `realtor.search.properties` | Property[] | $0.0035/次 · 每页约 20 条结果 |
| [Realtor.com 房源详情](https://okdata.online/zh/apis/realtor/properties/get/) | `realtor.get.property` | Property | $0.0035/次 |

## 适合做什么

- 选品定价: `realtor.search.properties`, `realtor.get.property`
- 热点研究: `realtor.search.properties`
