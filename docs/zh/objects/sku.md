# Sku

> 商品的一个规格（尺码、颜色、套装），带自己的价格。

网页版：https://okdata.online/zh/docs/objects/sku/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 规格（SKU）ID。 |
| `product_id` | string | 商品 ID。 |
| `name` | string | 构成这个规格的选项。 |
| `price` | number \| null | 这个规格的价格，单位见 currency。 |
| `original_price` | number \| null | 折前价（不同的话）。 |
| `currency` | string | ISO 4217 货币代码。 |
| `image_url` | string \| null | 这个选项的图片。 |
| `stock` | integer \| null | 库存（显示的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Sku 的接口

- [抖音电商商品规格](https://okdata.online/zh/apis/douyin_shop/products/skus/list/) (`douyin_shop.products.skus.list`): $0.095/次 · 每页约 8 条结果
- [Amazon 商品卖家报价](https://okdata.online/zh/apis/amazon/products/offers/list/) (`amazon.products.offers.list`): $0.016/次 · 每页约 10 条结果
- [Amazon 商品库存](https://okdata.online/zh/apis/amazon/products/stock/get/) (`amazon.products.stock.get`): $0.016/次
- [Walmart 商品卖家报价](https://okdata.online/zh/apis/walmart/products/offers/list/) (`walmart.list.product_offers`): $0.12/次 · 每页约 10 条结果
- [Tokopedia 商品规格](https://okdata.online/zh/apis/tokopedia/products/skus/list/) (`tokopedia.list.product_skus`): $0.0025/次 · 每页约 10 条结果
- [懂车帝车型本地报价](https://okdata.online/zh/apis/dongchedi/cars/prices/list/) (`dongchedi.list.car_prices`): $0.06/次 · 每页约 50 条结果
