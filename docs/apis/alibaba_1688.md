# 1688 API

> China's wholesale marketplace: offers, tiered prices, suppliers and buyer reviews.

Canonical page: https://okdata.online/apis/alibaba_1688/

14 endpoints, $0.029 per call. Region: Mainland China. No 1688 login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) | `alibaba_1688.products.search` | Product[] | $0.029 per call · about 20 products per page |
| [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) | `alibaba_1688.products.get` | Product | $0.029 per call |
| [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/) | `alibaba_1688.products.reviews.list` | Review[] | $0.029 per call · about 10 reviews per page |
| [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) | `alibaba_1688.shops.products.list` | Product[] | $0.029 per call · about 20 products per page |
| [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/) | `alibaba_1688.products.search_by_image` | Product[] | $0.029 per call · about 20 products per page |
| [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/) | `alibaba_1688.cross_border.products.search` | Product[] | $0.029 per call · about 20 products per page |
| [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/) | `alibaba_1688.cross_border.products.search_by_image` | Product[] | $0.029 per call · about 20 products per page |
| [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/) | `alibaba_1688.factories.search` | Shop[] | $0.029 per call · about 20 results per page |
| [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/) | `alibaba_1688.categories.list` | ProductCategory[] | $0.029 per call · about 52 results per page |
| [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/) | `alibaba_1688.categories.products.list` | Product[] | $0.029 per call · about 20 products per page |
| [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) | `alibaba_1688.shops.get` | Shop | $0.029 per call |
| [1688 supplier categories](https://okdata.online/apis/alibaba_1688/shops/categories/list/) | `alibaba_1688.shops.categories.list` | ProductCategory[] | $0.029 per call · about 10 results per page |
| [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/) | `alibaba_1688.products.shipping.get` | ShippingQuote | $0.029 per call |
| [1688 product detail images](https://okdata.online/apis/alibaba_1688/products/detail_images/get/) | `alibaba_1688.products.detail_images.get` | ProductMedia | $0.029 per call |

## Good for

- Product research: `alibaba_1688.products.search`, `alibaba_1688.products.get`, `alibaba_1688.products.reviews.list`, `alibaba_1688.shops.products.list`, `alibaba_1688.products.search_by_image`, `alibaba_1688.cross_border.products.search`, `alibaba_1688.cross_border.products.search_by_image`, `alibaba_1688.factories.search`, `alibaba_1688.categories.list`, `alibaba_1688.categories.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.products.shipping.get`, `alibaba_1688.products.detail_images.get`
- Competitor monitoring: `alibaba_1688.products.search`, `alibaba_1688.shops.products.list`, `alibaba_1688.shops.get`, `alibaba_1688.shops.categories.list`
- Word of mouth: `alibaba_1688.products.reviews.list`
