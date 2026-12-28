# Product Hunt API

> Where new tech products launch: the top launches of the day, week or month, and the weekly, monthly and yearly leaderboards.

Canonical page: https://okdata.online/apis/producthunt/

5 endpoints, $0.0035 to $0.06 per call. Region: Global. No Product Hunt login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Product Hunt top launches](https://okdata.online/apis/producthunt/products/trending/) | `producthunt.products.trending` | Post[] | $0.0035 per call · about 20 products per page |
| [Product Hunt product details](https://okdata.online/apis/producthunt/products/get/) | `producthunt.products.get` | Post | $0.007 per call |
| [Product Hunt product reviews](https://okdata.online/apis/producthunt/products/reviews/list/) | `producthunt.products.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Product Hunt launches by category](https://okdata.online/apis/producthunt/categories/products/list/) | `producthunt.list.category_products` | Post[] | $0.06 per call · about 50 products per page |
| [Product Hunt leaderboard (week, month, year)](https://okdata.online/apis/producthunt/leaderboard/list/) | `producthunt.list.leaderboard` | Post[] | $0.06 per call · about 50 posts per page |

## Good for

- Trend research: `producthunt.products.trending`, `producthunt.list.category_products`, `producthunt.list.leaderboard`
- Product research: `producthunt.products.trending`, `producthunt.products.get`, `producthunt.list.category_products`, `producthunt.list.leaderboard`
- Competitor monitoring: `producthunt.products.get`, `producthunt.products.reviews.list`
- Word of mouth: `producthunt.products.reviews.list`
