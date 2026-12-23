# KeywordRank

> A keyword in a store's search: how often it is searched, how many results it has, and where the products or apps asked about appear in them.

Canonical page: https://okdata.online/docs/objects/keyword_rank/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword, as shoppers type it. |
| `search_volume` | integer \| null | Estimated searches a month in the store; 0 where too few to estimate. |
| `results` | integer \| null | Results the store shows for the keyword, where given. |
| `ranked_at` | string \| null | When the positions were seen, ISO 8601 in UTC. |
| `rankings` | KeywordPosition[] | Where each product or app asked about appears in the results, in the order asked. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### KeywordPosition

| Field | Type | Description |
|---|---|---|
| `id` | string | The product's ASIN on Amazon, the app's ID on the App Store or Google Play. |
| `position` | integer \| null | Its place in the search results, from 1. |
| `placement` | string \| null | Whether it shows there as an ad (sponsored) or not (organic). |

## Endpoints that return a KeywordRank

- [Amazon product ranked keywords](https://okdata.online/apis/amazon/products/keywords/list/) (`amazon.list.ranked_keywords`): $0.60 per call · about 20 results per page
- [Amazon shared keywords of products](https://okdata.online/apis/amazon/keywords/intersections/list/) (`amazon.list.keyword_intersections`): $0.028 per call · about 100 results per page
