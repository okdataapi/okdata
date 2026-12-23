# SEO data API

> Search and link data for any website: Google keyword figures, ideas and monthly volume; a domain's Google rankings, search competitors and ranked keywords, and the keywords two domains share; a site's backlinks, linking domains, anchor texts, most-linked pages and link history. Domain and page level only.

Canonical page: https://okdata.online/apis/seo/

15 endpoints, $0.045 to $0.38 per call. Region: Global. No SEO data login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Google keyword metrics](https://okdata.online/apis/seo/keywords/metrics/list/) | `seo.list.keyword_metrics` | SearchKeyword[] | $0.38 per call · about 100 results per page |
| [Google keyword ideas](https://okdata.online/apis/seo/keywords/related/) | `seo.related.keywords` | SearchKeyword[] | $0.095 per call · about 100 results per page |
| [Google search volume by month](https://okdata.online/apis/seo/keywords/volume/history/) | `seo.history.search_volume` | SearchKeyword[] | $0.38 per call · about 100 results per page |
| [A domain's Google rankings](https://okdata.online/apis/seo/domains/get/) | `seo.get.domain_ranking` | DomainRanking | $0.045 per call |
| [Search competitors of a domain](https://okdata.online/apis/seo/domains/competitors/list/) | `seo.list.search_competitors` | DomainRanking[] | $0.095 per call · about 100 results per page |
| [Keywords a domain ranks for](https://okdata.online/apis/seo/domains/keywords/list/) | `seo.list.ranked_keywords` | SearchKeyword[] | $0.095 per call · about 100 results per page |
| [Keywords two domains share](https://okdata.online/apis/seo/keywords/intersections/list/) | `seo.list.keyword_intersections` | SearchKeyword[] | $0.095 per call · about 100 results per page |
| [Backlink summary of a site](https://okdata.online/apis/seo/backlinks/summary/get/) | `seo.get.backlink_summary` | LinkProfile | $0.095 per call |
| [Backlink history by month](https://okdata.online/apis/seo/backlinks/history/) | `seo.history.backlinks` | LinkProfile[] | $0.12 per call · about 100 results per page |
| [Domains linking to a site](https://okdata.online/apis/seo/backlinks/referring_domains/list/) | `seo.list.referring_domains` | LinkProfile[] | $0.095 per call · about 100 results per page |
| [Anchor texts of links to a site](https://okdata.online/apis/seo/backlinks/anchors/list/) | `seo.list.backlink_anchors` | LinkProfile[] | $0.095 per call · about 100 results per page |
| [Most-linked pages of a site](https://okdata.online/apis/seo/backlinks/pages/list/) | `seo.list.top_linked_pages` | LinkProfile[] | $0.095 per call · about 100 results per page |
| [Backlink competitors of a site](https://okdata.online/apis/seo/backlinks/competitors/list/) | `seo.list.backlink_competitors` | LinkProfile[] | $0.095 per call · about 100 results per page |
| [Backlink counts of many sites](https://okdata.online/apis/seo/backlinks/counts/list/) | `seo.list.backlink_counts` | LinkProfile[] | $0.24 per call · about 1000 results per page |
| [Backlinks of a site](https://okdata.online/apis/seo/backlinks/list/) | `seo.list.backlinks` | Backlink[] | $0.095 per call · about 100 results per page |

## Good for

- Trend research: `seo.list.keyword_metrics`, `seo.related.keywords`, `seo.history.search_volume`
- Content research: `seo.list.keyword_metrics`, `seo.related.keywords`, `seo.history.search_volume`, `seo.get.domain_ranking`, `seo.list.search_competitors`, `seo.list.ranked_keywords`, `seo.list.keyword_intersections`, `seo.get.backlink_summary`, `seo.history.backlinks`, `seo.list.referring_domains`, `seo.list.backlink_anchors`, `seo.list.top_linked_pages`, `seo.list.backlink_competitors`, `seo.list.backlink_counts`, `seo.list.backlinks`
- Competitor monitoring: `seo.get.domain_ranking`, `seo.list.search_competitors`, `seo.list.ranked_keywords`, `seo.list.keyword_intersections`, `seo.get.backlink_summary`, `seo.history.backlinks`, `seo.list.referring_domains`, `seo.list.backlink_anchors`, `seo.list.top_linked_pages`, `seo.list.backlink_competitors`, `seo.list.backlink_counts`, `seo.list.backlinks`
