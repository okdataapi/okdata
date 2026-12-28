# Wildberries API

> Russia's biggest online marketplace: a product's listing with its photos, specifications and size table, its buyer reviews with pros and cons, and the questions buyers asked with the seller's answers.

Canonical page: https://okdata.online/apis/wildberries/

3 endpoints, $0.0025 to $0.012 per call. Region: Global. No Wildberries login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Wildberries product details](https://okdata.online/apis/wildberries/products/get/) | `wildberries.get.product` | Product | $0.0025 per call |
| [Wildberries product reviews](https://okdata.online/apis/wildberries/products/reviews/list/) | `wildberries.list.product_reviews` | Review[] | $0.012 per call · about 20 reviews per page |
| [Wildberries product questions](https://okdata.online/apis/wildberries/products/questions/list/) | `wildberries.list.product_questions` | Question[] | $0.012 per call · about 20 results per page |

## Good for

- Product research: `wildberries.get.product`, `wildberries.list.product_reviews`, `wildberries.list.product_questions`
- Word of mouth: `wildberries.list.product_reviews`, `wildberries.list.product_questions`
