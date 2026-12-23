# SearchKeyword

> A Google search keyword: searches a month, cost per click, ad competition, ranking difficulty and intent, and where the domains asked about rank for it.

Canonical page: https://okdata.online/docs/objects/search_keyword/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword. |
| `country` | string \| null | The search market, as a two-letter code (US, GB, DE…). |
| `language` | string \| null | The search language, as a two-letter code (en, de…). |
| `search_volume` | integer \| null | Average Google searches a month over the last 12 months. |
| `cpc` | number \| null | Average cost per click of a search ad, in US dollars. |
| `competition` | number \| null | Competition for search ads, 0 to 1. |
| `difficulty` | integer \| null | How hard it is to reach the top 10, 0 to 100 (an estimate). |
| `intent` | string \| null | What searchers want: informational, navigational, commercial or transactional (an estimate). |
| `monthly_searches` | object \| null | Searches by month, newest first, keyed YYYY-MM. |
| `rankings` | SearchRanking[] | Where each domain asked about shows for the keyword, in the order asked; empty when no domain was asked about. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### SearchRanking

| Field | Type | Description |
|---|---|---|
| `domain` | string \| null | The result's domain. |
| `url` | string \| null | The result's link. |
| `title` | string \| null | The result's title. |
| `type` | string \| null | organic, paid, featured_snippet, local_pack… |
| `position` | integer \| null | Its place among results of its type, from 1. |
| `est_traffic` | number \| null | Estimated visits a month it brings. |

## Endpoints that return a SearchKeyword

- [Google keyword metrics](https://okdata.online/apis/seo/keywords/metrics/list/) (`seo.list.keyword_metrics`): $0.38 per call · about 100 results per page
- [Google keyword ideas](https://okdata.online/apis/seo/keywords/related/) (`seo.related.keywords`): $0.095 per call · about 100 results per page
- [Google search volume by month](https://okdata.online/apis/seo/keywords/volume/history/) (`seo.history.search_volume`): $0.38 per call · about 100 results per page
- [Keywords a domain ranks for](https://okdata.online/apis/seo/domains/keywords/list/) (`seo.list.ranked_keywords`): $0.095 per call · about 100 results per page
- [Keywords two domains share](https://okdata.online/apis/seo/keywords/intersections/list/) (`seo.list.keyword_intersections`): $0.095 per call · about 100 results per page
