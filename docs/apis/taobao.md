# Taobao & Tmall API

> Product search, details with SKUs, buyer reviews, a shop's products, a category page's products and the trending searches.

Canonical page: https://okdata.online/apis/taobao/

10 endpoints, $0.007 to $0.095 per call. Region: Mainland China. No Taobao & Tmall login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Taobao product search](https://okdata.online/apis/taobao/products/search/) | `taobao.products.search` | Product[] | $0.075 per call · about 10 products per page |
| [Taobao product details](https://okdata.online/apis/taobao/products/get/) | `taobao.products.get` | Product | $0.06 per call |
| [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) | `taobao.products.reviews.list` | Review[] | $0.075 per call · about 20 reviews per page |
| [Taobao shop products](https://okdata.online/apis/taobao/shops/products/list/) | `taobao.shops.products.list` | Product[] | $0.075 per call · about 60 products per page |
| [Taobao shop profile](https://okdata.online/apis/taobao/shops/get/) | `taobao.shops.get` | Shop | $0.095 per call |
| [Taobao product Q&A](https://okdata.online/apis/taobao/products/questions/list/) | `taobao.products.questions.list` | Question[] | $0.06 per call · about 10 results per page |
| [Taobao product detail images](https://okdata.online/apis/taobao/products/detail_images/get/) | `taobao.products.detail_images.get` | ProductMedia | $0.035 per call |
| [Taobao product sales](https://okdata.online/apis/taobao/products/sales/get/) | `taobao.products.sales.get` | ProductSales | $0.06 per call |
| [Taobao trending searches](https://okdata.online/apis/taobao/trends/list/) | `taobao.list.trends` | Trend[] | $0.007 per call · about 10 board entries per page |
| [Taobao category products](https://okdata.online/apis/taobao/categories/products/list/) | `taobao.list.category_products` | Product[] | $0.045 per call · about 20 products per page |

## Good for

- Product research: `taobao.products.search`, `taobao.products.get`, `taobao.products.reviews.list`, `taobao.shops.products.list`, `taobao.products.questions.list`, `taobao.products.detail_images.get`, `taobao.products.sales.get`, `taobao.list.trends`, `taobao.list.category_products`
- Competitor monitoring: `taobao.products.search`, `taobao.products.get`, `taobao.shops.products.list`, `taobao.shops.get`, `taobao.list.category_products`
- Word of mouth: `taobao.products.reviews.list`, `taobao.products.questions.list`
- Trend research: `taobao.list.trends`
