# Product Hunt API

> Where new tech products launch: the top launches of the day, week or month.

Canonical page: https://okdata.online/apis/producthunt/

3 endpoints, $0.003 to $0.006 per call. Region: Global. No Product Hunt login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Product Hunt top launches](https://okdata.online/apis/producthunt/products/trending/) | `producthunt.products.trending` | Post[] | $0.003 per call · about 20 products per page |
| [Product Hunt product details](https://okdata.online/apis/producthunt/products/get/) | `producthunt.products.get` | Post | $0.006 per call |
| [Product Hunt product reviews](https://okdata.online/apis/producthunt/products/reviews/list/) | `producthunt.products.reviews.list` | Review[] | $0.003 per call · about 20 reviews per page |

## Good for

- Trend research: `producthunt.products.trending`
- Product research: `producthunt.products.trending`, `producthunt.products.get`
- Competitor monitoring: `producthunt.products.get`, `producthunt.products.reviews.list`
- Word of mouth: `producthunt.products.reviews.list`
