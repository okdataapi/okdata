# 阿里巴巴国际站 API

> 全球 B2B 外贸批发平台：海外买家的采购需求（RFQ）和详情、供应商搜索和类目供应商排行、供应商评价、相关商品、可定制商品、以图搜货，以及运费估算。

网页版：https://okdata.online/zh/apis/alibaba_intl/

18 个接口，每次 $0.0025 到 $0.06。地区：海外。不需要阿里巴巴国际站账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [阿里巴巴国际站采购需求（RFQ）](https://okdata.online/zh/apis/alibaba_intl/buying_requests/list/) | `alibaba_intl.list.buying_requests` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [阿里巴巴国际站采购需求详情](https://okdata.online/zh/apis/alibaba_intl/buying_requests/get/) | `alibaba_intl.get.buying_request` | Post | $0.0025/次 |
| [阿里巴巴国际站相关商品](https://okdata.online/zh/apis/alibaba_intl/products/related/) | `alibaba_intl.related.products` | Product[] | $0.06/次 · 每页约 100 个商品 |
| [阿里巴巴国际站可定制商品](https://okdata.online/zh/apis/alibaba_intl/products/customizable/list/) | `alibaba_intl.list.customizable_products` | Product[] | $0.06/次 · 每页约 120 个商品 |
| [阿里巴巴国际站以图搜货](https://okdata.online/zh/apis/alibaba_intl/products/search_by_image/) | `alibaba_intl.search.products_by_image` | Product[] | $0.007/次 · 每页约 20 个商品 |
| [阿里巴巴国际站运费估算](https://okdata.online/zh/apis/alibaba_intl/products/shipping/get/) | `alibaba_intl.get.product_shipping` | ShippingQuote | $0.035/次 |
| [阿里巴巴国际站供应商搜索](https://okdata.online/zh/apis/alibaba_intl/suppliers/search/) | `alibaba_intl.search.suppliers` | Shop[] | $0.035/次 · 每页约 20 条结果 |
| [阿里巴巴国际站类目供应商排行](https://okdata.online/zh/apis/alibaba_intl/suppliers/top/list/) | `alibaba_intl.list.top_suppliers` | Shop[] | $0.06/次 · 每页约 20 条结果 |
| [阿里巴巴国际站供应商评价](https://okdata.online/zh/apis/alibaba_intl/suppliers/reviews/list/) | `alibaba_intl.list.supplier_reviews` | Review[] | $0.045/次 · 每页约 20 条评价 |
| [阿里巴巴国际站供应商详情](https://okdata.online/zh/apis/alibaba_intl/suppliers/get/) | `alibaba_intl.get.supplier` | Shop | $0.0025/次 |
| [阿里巴巴国际站供应商商品](https://okdata.online/zh/apis/alibaba_intl/suppliers/products/list/) | `alibaba_intl.list.supplier_products` | Product[] | $0.028/次 · 每页约 16 个商品 |
| [阿里巴巴国际站商品搜索](https://okdata.online/zh/apis/alibaba_intl/products/search/) | `alibaba_intl.search.products` | Product[] | $0.005/次 · 每页约 48 个商品 |
| [阿里巴巴国际站商品详情](https://okdata.online/zh/apis/alibaba_intl/products/get/) | `alibaba_intl.get.product` | Product | $0.0025/次 |
| [阿里巴巴国际站商品评价](https://okdata.online/zh/apis/alibaba_intl/products/reviews/list/) | `alibaba_intl.list.product_reviews` | Review[] | $0.016/次 · 每页约 20 条评价 |
| [阿里巴巴国际站类目](https://okdata.online/zh/apis/alibaba_intl/categories/list/) | `alibaba_intl.list.categories` | ProductCategory[] | $0.007/次 · 每页约 50 条结果 |
| [阿里巴巴国际站类目商品](https://okdata.online/zh/apis/alibaba_intl/categories/products/list/) | `alibaba_intl.list.category_products` | Product[] | $0.06/次 · 每页约 48 个商品 |
| [阿里巴巴国际站搜索联想词](https://okdata.online/zh/apis/alibaba_intl/keywords/related/) | `alibaba_intl.related.keywords` | KeywordRelated[] | $0.007/次 · 每页约 10 条结果 |
| [阿里巴巴国际站热门搜索](https://okdata.online/zh/apis/alibaba_intl/trends/list/) | `alibaba_intl.list.trends` | Trend[] | $0.007/次 · 每页约 18 条榜单 |

## 适合做什么

- 选品定价: `alibaba_intl.list.buying_requests`, `alibaba_intl.get.buying_request`, `alibaba_intl.related.products`, `alibaba_intl.list.customizable_products`, `alibaba_intl.search.products_by_image`, `alibaba_intl.get.product_shipping`, `alibaba_intl.search.suppliers`, `alibaba_intl.list.top_suppliers`, `alibaba_intl.get.supplier`, `alibaba_intl.list.supplier_products`, `alibaba_intl.search.products`, `alibaba_intl.get.product`, `alibaba_intl.list.product_reviews`, `alibaba_intl.list.categories`, `alibaba_intl.list.category_products`, `alibaba_intl.related.keywords`, `alibaba_intl.list.trends`
- 热点研究: `alibaba_intl.list.buying_requests`, `alibaba_intl.related.keywords`, `alibaba_intl.list.trends`
- 竞品监控: `alibaba_intl.related.products`, `alibaba_intl.search.suppliers`, `alibaba_intl.list.top_suppliers`, `alibaba_intl.list.supplier_reviews`, `alibaba_intl.get.supplier`, `alibaba_intl.list.supplier_products`, `alibaba_intl.search.products`, `alibaba_intl.get.product`
- 口碑分析: `alibaba_intl.list.supplier_reviews`, `alibaba_intl.list.product_reviews`
