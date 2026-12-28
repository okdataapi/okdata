# Sku

> A variant of a product (size, colour, bundle) with its own price.

Canonical page: https://okdata.online/docs/objects/sku/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Variant (SKU) ID. |
| `product_id` | string | The product. |
| `name` | string | The options that make the variant. |
| `price` | number \| null | Price of the variant, in the currency given. |
| `original_price` | number \| null | Price before discount, where it differs. |
| `currency` | string | ISO 4217 currency code. |
| `image_url` | string \| null | Picture of the option. |
| `stock` | integer \| null | Units in stock, where shown. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Sku

- [Douyin Shop product variants](https://okdata.online/apis/douyin_shop/products/skus/list/) (`douyin_shop.products.skus.list`): $0.095 per call · about 8 results per page
- [Amazon product offers](https://okdata.online/apis/amazon/products/offers/list/) (`amazon.products.offers.list`): $0.016 per call · about 10 results per page
- [Amazon product stock](https://okdata.online/apis/amazon/products/stock/get/) (`amazon.products.stock.get`): $0.016 per call
- [Walmart product offers](https://okdata.online/apis/walmart/products/offers/list/) (`walmart.list.product_offers`): $0.12 per call · about 10 results per page
- [Tokopedia product variants](https://okdata.online/apis/tokopedia/products/skus/list/) (`tokopedia.list.product_skus`): $0.0025 per call · about 10 results per page
- [Dongchedi car prices by city](https://okdata.online/apis/dongchedi/cars/prices/list/) (`dongchedi.list.car_prices`): $0.06 per call · about 50 results per page
