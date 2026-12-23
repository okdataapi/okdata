# DomainRanking

> A domain's place in Google's results in one country: how many keywords it ranks for, at which positions, and the visits and ad value they are estimated to bring.

Canonical page: https://okdata.online/docs/objects/domain_ranking/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain. |
| `country` | string \| null | The search market, as a two-letter code (US, GB, DE…). |
| `language` | string \| null | The search language, as a two-letter code (en, de…). |
| `keywords` | integer \| null | Keywords it ranks for in Google's organic results. |
| `est_traffic` | number \| null | Estimated organic visits a month from those keywords. |
| `est_traffic_cost` | number \| null | What those visits would cost as search ads, in US dollars a month (an estimate). |
| `positions` | object \| null | Keywords by position band in the organic results: "1", "2-3", "4-10", "11-20" and on to "91-100". |
| `paid_keywords` | integer \| null | Keywords it shows search ads for. |
| `shared_keywords` | integer \| null | For a competing domain: keywords both it and the domain asked about rank for; null otherwise. |
| `avg_position` | number \| null | For a competing domain: its average position on those shared keywords; null otherwise. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a DomainRanking

- [A domain's Google rankings](https://okdata.online/apis/seo/domains/get/) (`seo.get.domain_ranking`): $0.045 per call
- [Search competitors of a domain](https://okdata.online/apis/seo/domains/competitors/list/) (`seo.list.search_competitors`): $0.095 per call · about 100 results per page
