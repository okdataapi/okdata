# Zillow API

> 美国房源：按城市、街区或邮编找房子，以及单套房子的 Zestimate 估价、租金估价、税务评估和上次成交。不含经纪人联系方式。

网页版：https://okdata.online/zh/apis/zillow/

2 个接口，每次 $0.0035。地区：海外。不需要Zillow账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Zillow 房源搜索](https://okdata.online/zh/apis/zillow/properties/search/) | `zillow.search.properties` | Property[] | $0.0035/次 · 每页约 20 条结果 |
| [Zillow 房源详情](https://okdata.online/zh/apis/zillow/properties/get/) | `zillow.get.property` | Property | $0.0035/次 |

## 适合做什么

- 选品定价: `zillow.search.properties`, `zillow.get.property`
- 热点研究: `zillow.search.properties`
