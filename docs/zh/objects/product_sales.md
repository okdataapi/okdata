# ProductSales

> 商品近 30 天的销量。

网页版：https://okdata.online/zh/docs/objects/product_sales/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID。 |
| `url` | string | 商品链接。 |
| `sold_30d` | integer \| null | 近 30 天付款件数。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 ProductSales 的接口

- [淘宝商品销量](https://okdata.online/zh/apis/taobao/products/sales/get/) (`taobao.products.sales.get`): $0.06/次
