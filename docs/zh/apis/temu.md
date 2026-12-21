# Temu API

> Temu 商品：带价格、折扣和销量的搜索，以及带款式和规格参数的商品详情。

网页版：https://okdata.online/zh/apis/temu/

2 个接口，每次 $0.0035 到 $0.007。地区：海外。不需要Temu账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Temu 商品搜索](https://okdata.online/zh/apis/temu/products/search/) | `temu.products.search` | Product[] | $0.0035/次 · 每页约 40 个商品 |
| [Temu 商品详情](https://okdata.online/zh/apis/temu/products/get/) | `temu.products.get` | Product | $0.007/次 |

## 适合做什么

- 选品定价: `temu.products.search`, `temu.products.get`
- 竞品监控: `temu.products.search`
