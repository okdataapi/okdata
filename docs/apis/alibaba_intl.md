# Alibaba.com API

> The global B2B marketplace where importers buy from manufacturers: buyers' requests (RFQs) and their details, supplier search and each category's top suppliers, supplier reviews, related, customizable and image-matched products, and shipping estimates.

Canonical page: https://okdata.online/apis/alibaba_intl/

18 endpoints, $0.0025 to $0.06 per call. Region: Global. No Alibaba.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Alibaba.com buying requests (RFQs)](https://okdata.online/apis/alibaba_intl/buying_requests/list/) | `alibaba_intl.list.buying_requests` | Post[] | $0.06 per call · about 20 posts per page |
| [Alibaba.com buying request details](https://okdata.online/apis/alibaba_intl/buying_requests/get/) | `alibaba_intl.get.buying_request` | Post | $0.0025 per call |
| [Alibaba.com related products](https://okdata.online/apis/alibaba_intl/products/related/) | `alibaba_intl.related.products` | Product[] | $0.06 per call · about 100 products per page |
| [Alibaba.com customizable products](https://okdata.online/apis/alibaba_intl/products/customizable/list/) | `alibaba_intl.list.customizable_products` | Product[] | $0.06 per call · about 120 products per page |
| [Alibaba.com search by image](https://okdata.online/apis/alibaba_intl/products/search_by_image/) | `alibaba_intl.search.products_by_image` | Product[] | $0.007 per call · about 20 products per page |
| [Alibaba.com shipping estimate](https://okdata.online/apis/alibaba_intl/products/shipping/get/) | `alibaba_intl.get.product_shipping` | ShippingQuote | $0.035 per call |
| [Alibaba.com supplier search](https://okdata.online/apis/alibaba_intl/suppliers/search/) | `alibaba_intl.search.suppliers` | Shop[] | $0.035 per call · about 20 results per page |
| [Alibaba.com top suppliers in a category](https://okdata.online/apis/alibaba_intl/suppliers/top/list/) | `alibaba_intl.list.top_suppliers` | Shop[] | $0.06 per call · about 20 results per page |
| [Alibaba.com supplier reviews](https://okdata.online/apis/alibaba_intl/suppliers/reviews/list/) | `alibaba_intl.list.supplier_reviews` | Review[] | $0.045 per call · about 20 reviews per page |
| [Alibaba.com supplier profile](https://okdata.online/apis/alibaba_intl/suppliers/get/) | `alibaba_intl.get.supplier` | Shop | $0.0025 per call |
| [Alibaba.com supplier products](https://okdata.online/apis/alibaba_intl/suppliers/products/list/) | `alibaba_intl.list.supplier_products` | Product[] | $0.028 per call · about 16 products per page |
| [Alibaba.com product search](https://okdata.online/apis/alibaba_intl/products/search/) | `alibaba_intl.search.products` | Product[] | $0.005 per call · about 48 products per page |
| [Alibaba.com product details](https://okdata.online/apis/alibaba_intl/products/get/) | `alibaba_intl.get.product` | Product | $0.0025 per call |
| [Alibaba.com product reviews](https://okdata.online/apis/alibaba_intl/products/reviews/list/) | `alibaba_intl.list.product_reviews` | Review[] | $0.016 per call · about 20 reviews per page |
| [Alibaba.com categories](https://okdata.online/apis/alibaba_intl/categories/list/) | `alibaba_intl.list.categories` | ProductCategory[] | $0.007 per call · about 50 results per page |
| [Alibaba.com products in a category](https://okdata.online/apis/alibaba_intl/categories/products/list/) | `alibaba_intl.list.category_products` | Product[] | $0.06 per call · about 48 products per page |
| [Alibaba.com search suggestions](https://okdata.online/apis/alibaba_intl/keywords/related/) | `alibaba_intl.related.keywords` | KeywordRelated[] | $0.007 per call · about 10 results per page |
| [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/) | `alibaba_intl.list.trends` | Trend[] | $0.007 per call · about 18 board entries per page |

## Good for

- Product research: `alibaba_intl.list.buying_requests`, `alibaba_intl.get.buying_request`, `alibaba_intl.related.products`, `alibaba_intl.list.customizable_products`, `alibaba_intl.search.products_by_image`, `alibaba_intl.get.product_shipping`, `alibaba_intl.search.suppliers`, `alibaba_intl.list.top_suppliers`, `alibaba_intl.get.supplier`, `alibaba_intl.list.supplier_products`, `alibaba_intl.search.products`, `alibaba_intl.get.product`, `alibaba_intl.list.product_reviews`, `alibaba_intl.list.categories`, `alibaba_intl.list.category_products`, `alibaba_intl.related.keywords`, `alibaba_intl.list.trends`
- Trend research: `alibaba_intl.list.buying_requests`, `alibaba_intl.related.keywords`, `alibaba_intl.list.trends`
- Competitor monitoring: `alibaba_intl.related.products`, `alibaba_intl.search.suppliers`, `alibaba_intl.list.top_suppliers`, `alibaba_intl.list.supplier_reviews`, `alibaba_intl.get.supplier`, `alibaba_intl.list.supplier_products`, `alibaba_intl.search.products`, `alibaba_intl.get.product`
- Word of mouth: `alibaba_intl.list.supplier_reviews`, `alibaba_intl.list.product_reviews`
