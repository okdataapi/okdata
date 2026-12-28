# 全网 API

> 一次拿到多个平台的热榜：微博、知乎、百度、头条、抖音、B站、小红书、快手。

网页版：https://okdata.online/zh/apis/all/

11 个接口，每次 $0.0025 到 $0.06。地区：中国大陆。不需要全网账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/) | `all.texts.check` | TextCheck | $0.028/次 |
| [全网热榜](https://okdata.online/zh/apis/all/trends/list/) | `all.trends.list` | Trend[] | $0.035/次 · 每页约 400 条榜单 |
| [城市实时天气](https://okdata.online/zh/apis/all/weather/get/) | `all.get.weather` | Weather | $0.0025/次 |
| [城市 7 天天气预报](https://okdata.online/zh/apis/all/weather/forecast/) | `all.list.weather_forecasts` | Weather[] | $0.0025/次 · 每页约 7 条结果 |
| [城市逐小时天气](https://okdata.online/zh/apis/all/weather/hourly/) | `all.list.hourly_weather_forecasts` | Weather[] | $0.0025/次 · 每页约 25 条结果 |
| [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/) | `all.list.gold_prices` | Quote[] | $0.0025/次 · 每页约 11 条结果 |
| [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/) | `all.get.crude_oil_price` | Quote | $0.0025/次 |
| [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/) | `all.list.bank_exchange_rates` | Quote[] | $0.0025/次 · 每页约 50 条结果 |
| [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/) | `all.get.barcode_product` | BarcodeProduct | $0.007/次 |
| [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/) | `all.list.traffic_restrictions` | TrafficRestriction[] | $0.007/次 · 每页约 10 条结果 |
| [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/) | `all.search.posts` | Post[] | $0.06/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `all.texts.check`, `all.get.weather`, `all.list.weather_forecasts`, `all.list.hourly_weather_forecasts`, `all.list.traffic_restrictions`
- 热点研究: `all.trends.list`, `all.list.gold_prices`, `all.get.crude_oil_price`, `all.list.bank_exchange_rates`, `all.search.posts`
- 选品定价: `all.get.barcode_product`
- 口碑分析: `all.search.posts`
- 竞品监控: `all.search.posts`
