# Tokopedia API

> One of Indonesia's biggest marketplaces: product search with prices and units sold, a product's details, reviews and rating breakdown, a product's variants with their prices and stock, and its related products, a store's profile, ratings, shelves, products and reviews, the store search, the category tree and a category's products, today's deals and search suggestions.

Canonical page: https://okdata.online/apis/tokopedia/

16 endpoints, $0.0025 to $0.022 per call. Region: Global. No Tokopedia login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Tokopedia product search](https://okdata.online/apis/tokopedia/products/search/) | `tokopedia.search.products` | Product[] | $0.022 per call · about 20 products per page |
| [Tokopedia product details](https://okdata.online/apis/tokopedia/products/get/) | `tokopedia.get.product` | Product | $0.0025 per call |
| [Tokopedia product reviews](https://okdata.online/apis/tokopedia/products/reviews/list/) | `tokopedia.list.product_reviews` | Review[] | $0.012 per call · about 20 reviews per page |
| [Tokopedia product rating breakdown](https://okdata.online/apis/tokopedia/products/review_summary/get/) | `tokopedia.get.product_review_summary` | ReviewSummary | $0.007 per call |
| [Tokopedia store profile](https://okdata.online/apis/tokopedia/shops/get/) | `tokopedia.get.shop` | Shop | $0.0035 per call |
| [Tokopedia store products](https://okdata.online/apis/tokopedia/shops/products/list/) | `tokopedia.list.shop_products` | Product[] | $0.022 per call · about 20 products per page |
| [Tokopedia store ratings](https://okdata.online/apis/tokopedia/shops/ratings/get/) | `tokopedia.get.shop_ratings` | Shop | $0.0035 per call |
| [Tokopedia store shelves](https://okdata.online/apis/tokopedia/shops/showcases/list/) | `tokopedia.list.shop_showcases` | ProductCategory[] | $0.007 per call · about 40 results per page |
| [Tokopedia categories](https://okdata.online/apis/tokopedia/categories/list/) | `tokopedia.list.categories` | ProductCategory[] | $0.007 per call · about 30 results per page |
| [Tokopedia today's deals](https://okdata.online/apis/tokopedia/deals/list/) | `tokopedia.list.deals` | Product[] | $0.012 per call · about 20 products per page |
| [Tokopedia category products](https://okdata.online/apis/tokopedia/categories/products/list/) | `tokopedia.list.category_products` | Product[] | $0.012 per call · about 20 products per page |
| [Tokopedia related products](https://okdata.online/apis/tokopedia/products/related/) | `tokopedia.related.products` | Product[] | $0.007 per call · about 12 products per page |
| [Tokopedia product variants](https://okdata.online/apis/tokopedia/products/skus/list/) | `tokopedia.list.product_skus` | Sku[] | $0.0025 per call · about 10 results per page |
| [Reviews of a Tokopedia store's products](https://okdata.online/apis/tokopedia/shops/reviews/list/) | `tokopedia.list.shop_reviews` | Review[] | $0.009 per call · about 20 reviews per page |
| [Tokopedia store search](https://okdata.online/apis/tokopedia/shops/search/) | `tokopedia.search.shops` | Shop[] | $0.005 per call · about 10 results per page |
| [Tokopedia search suggestions](https://okdata.online/apis/tokopedia/suggestions/list/) | `tokopedia.list.search_suggestions` | Trend[] | $0.007 per call · about 10 board entries per page |

## Good for

- Product research: `tokopedia.search.products`, `tokopedia.get.product`, `tokopedia.list.product_reviews`, `tokopedia.get.product_review_summary`, `tokopedia.list.shop_products`, `tokopedia.list.categories`, `tokopedia.list.deals`, `tokopedia.list.category_products`, `tokopedia.related.products`, `tokopedia.list.product_skus`, `tokopedia.search.shops`, `tokopedia.list.search_suggestions`
- Competitor monitoring: `tokopedia.search.products`, `tokopedia.get.shop`, `tokopedia.list.shop_products`, `tokopedia.get.shop_ratings`, `tokopedia.list.shop_showcases`, `tokopedia.list.deals`, `tokopedia.list.category_products`, `tokopedia.related.products`, `tokopedia.list.product_skus`, `tokopedia.list.shop_reviews`, `tokopedia.search.shops`
- Word of mouth: `tokopedia.list.product_reviews`, `tokopedia.get.product_review_summary`, `tokopedia.get.shop_ratings`, `tokopedia.list.shop_reviews`
- Trend research: `tokopedia.list.search_suggestions`
