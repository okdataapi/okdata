# JD.com API

> Product search, details with variants, description images, prices, buyer reviews, a shop's products and search suggestions.

Canonical page: https://okdata.online/apis/jd/

13 endpoints, $0.005 to $0.48 per call. Region: Mainland China. No JD.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [JD.com product search](https://okdata.online/apis/jd/products/search/) | `jd.products.search` | Product[] | $0.06 per call · about 48 products per page |
| [JD.com product details](https://okdata.online/apis/jd/products/get/) | `jd.products.get` | Product | $0.15 per call |
| [JD.com product description](https://okdata.online/apis/jd/products/description/get/) | `jd.products.description.get` | ProductMedia | $0.06 per call |
| [JD.com price](https://okdata.online/apis/jd/products/prices/get/) | `jd.products.prices.get` | Product[] | $0.48 per call · about 1 products per page |
| [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/) | `jd.shops.products.list` | Product[] | $0.075 per call · about 24 products per page |
| [JD.com trending searches](https://okdata.online/apis/jd/trends/list/) | `jd.list.trends` | Trend[] | $0.007 per call · about 14 board entries per page |
| [JD.com categories](https://okdata.online/apis/jd/categories/list/) | `jd.list.categories` | ProductCategory[] | $0.007 per call · about 233 results per page |
| [JD.com shop](https://okdata.online/apis/jd/shops/get/) | `jd.get.shop` | Shop | $0.005 per call |
| [JD.com product questions](https://okdata.online/apis/jd/products/questions/list/) | `jd.list.product_questions` | Comment[] | $0.005 per call · about 10 comments per page |
| [JD.com answers to a question](https://okdata.online/apis/jd/questions/answers/list/) | `jd.list.question_answers` | Comment[] | $0.005 per call · about 10 comments per page |
| [JD.com product review summary](https://okdata.online/apis/jd/products/review_summary/get/) | `jd.get.product_review_summary` | ReviewSummary | $0.035 per call |
| [JD.com search suggestions](https://okdata.online/apis/jd/suggestions/list/) | `jd.list.search_suggestions` | Trend[] | $0.007 per call · about 13 board entries per page |
| [JD.com product reviews](https://okdata.online/apis/jd/products/reviews/list/) | `jd.list.product_reviews` | Review[] | $0.035 per call · about 10 reviews per page |

## Good for

- Product research: `jd.products.search`, `jd.products.get`, `jd.products.description.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.list.trends`, `jd.list.categories`, `jd.get.shop`, `jd.list.product_questions`, `jd.list.question_answers`, `jd.get.product_review_summary`, `jd.list.search_suggestions`, `jd.list.product_reviews`
- Competitor monitoring: `jd.products.search`, `jd.products.get`, `jd.products.prices.get`, `jd.shops.products.list`, `jd.get.shop`
- Trend research: `jd.list.trends`, `jd.list.search_suggestions`
- Word of mouth: `jd.list.product_questions`, `jd.list.question_answers`, `jd.get.product_review_summary`, `jd.list.product_reviews`
