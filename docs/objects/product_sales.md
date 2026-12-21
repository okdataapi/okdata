# ProductSales

> How many of a product sold in the last 30 days.

Canonical page: https://okdata.online/docs/objects/product_sales/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `product_id` | string | The product. |
| `url` | string | The product page. |
| `sold_30d` | integer \| null | Units paid for in the last 30 days. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a ProductSales

- [Taobao product sales](https://okdata.online/apis/taobao/products/sales/get/) (`taobao.products.sales.get`): $0.06 per call
