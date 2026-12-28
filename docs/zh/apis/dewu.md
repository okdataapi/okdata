# 得物 API

> 国内潮流和球鞋鉴定交易平台：商品当前最低价、各尺码价格区间、发售价、货号和尺码，以及国际站（POIZON）的商品搜索和每个尺码的韩元价格。

网页版：https://okdata.online/zh/apis/dewu/

3 个接口，每次 $0.0025 到 $0.022。地区：中国大陆。不需要得物账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [得物商品价格概要](https://okdata.online/zh/apis/dewu/products/get/) | `dewu.get.product` | Product | $0.012/次 |
| [得物商品搜索](https://okdata.online/zh/apis/dewu/products/search/) | `dewu.search.products` | Product[] | $0.022/次 · 每页约 20 个商品 |
| [得物商品详情和各尺码价格](https://okdata.online/zh/apis/dewu/products/sizes/get/) | `dewu.get.product_sizes` | Product | $0.0025/次 |

## 适合做什么

- 选品定价: `dewu.get.product`, `dewu.search.products`, `dewu.get.product_sizes`
- 竞品监控: `dewu.get.product`, `dewu.search.products`, `dewu.get.product_sizes`
