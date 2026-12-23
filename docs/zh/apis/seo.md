# SEO 数据 API

> 任意网站的搜索和外链数据：Google 关键词指标、相关词和逐月搜索量；域名的 Google 排名、搜索竞品、排名关键词以及两个域名的共同关键词；网站的外链、引用域名、锚文本、外链最多的页面和外链历史。只到域名和页面层面。

网页版：https://okdata.online/zh/apis/seo/

15 个接口，每次 $0.045 到 $0.38。地区：海外。不需要SEO 数据账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Google 关键词指标](https://okdata.online/zh/apis/seo/keywords/metrics/list/) | `seo.list.keyword_metrics` | SearchKeyword[] | $0.38/次 · 每页约 100 条结果 |
| [Google 相关关键词](https://okdata.online/zh/apis/seo/keywords/related/) | `seo.related.keywords` | SearchKeyword[] | $0.095/次 · 每页约 100 条结果 |
| [Google 关键词逐月搜索量](https://okdata.online/zh/apis/seo/keywords/volume/history/) | `seo.history.search_volume` | SearchKeyword[] | $0.38/次 · 每页约 100 条结果 |
| [域名的 Google 排名概况](https://okdata.online/zh/apis/seo/domains/get/) | `seo.get.domain_ranking` | DomainRanking | $0.045/次 |
| [域名的搜索竞争对手](https://okdata.online/zh/apis/seo/domains/competitors/list/) | `seo.list.search_competitors` | DomainRanking[] | $0.095/次 · 每页约 100 条结果 |
| [域名有排名的关键词](https://okdata.online/zh/apis/seo/domains/keywords/list/) | `seo.list.ranked_keywords` | SearchKeyword[] | $0.095/次 · 每页约 100 条结果 |
| [两个域名的共同关键词](https://okdata.online/zh/apis/seo/keywords/intersections/list/) | `seo.list.keyword_intersections` | SearchKeyword[] | $0.095/次 · 每页约 100 条结果 |
| [网站外链概况](https://okdata.online/zh/apis/seo/backlinks/summary/get/) | `seo.get.backlink_summary` | LinkProfile | $0.095/次 |
| [外链逐月历史](https://okdata.online/zh/apis/seo/backlinks/history/) | `seo.history.backlinks` | LinkProfile[] | $0.12/次 · 每页约 100 条结果 |
| [链接到网站的域名](https://okdata.online/zh/apis/seo/backlinks/referring_domains/list/) | `seo.list.referring_domains` | LinkProfile[] | $0.095/次 · 每页约 100 条结果 |
| [外链锚文本](https://okdata.online/zh/apis/seo/backlinks/anchors/list/) | `seo.list.backlink_anchors` | LinkProfile[] | $0.095/次 · 每页约 100 条结果 |
| [网站外链最多的页面](https://okdata.online/zh/apis/seo/backlinks/pages/list/) | `seo.list.top_linked_pages` | LinkProfile[] | $0.095/次 · 每页约 100 条结果 |
| [外链竞争对手](https://okdata.online/zh/apis/seo/backlinks/competitors/list/) | `seo.list.backlink_competitors` | LinkProfile[] | $0.095/次 · 每页约 100 条结果 |
| [批量查外链数](https://okdata.online/zh/apis/seo/backlinks/counts/list/) | `seo.list.backlink_counts` | LinkProfile[] | $0.24/次 · 每页约 1000 条结果 |
| [网站外链明细](https://okdata.online/zh/apis/seo/backlinks/list/) | `seo.list.backlinks` | Backlink[] | $0.095/次 · 每页约 100 条结果 |

## 适合做什么

- 热点研究: `seo.list.keyword_metrics`, `seo.related.keywords`, `seo.history.search_volume`
- 内容调研: `seo.list.keyword_metrics`, `seo.related.keywords`, `seo.history.search_volume`, `seo.get.domain_ranking`, `seo.list.search_competitors`, `seo.list.ranked_keywords`, `seo.list.keyword_intersections`, `seo.get.backlink_summary`, `seo.history.backlinks`, `seo.list.referring_domains`, `seo.list.backlink_anchors`, `seo.list.top_linked_pages`, `seo.list.backlink_competitors`, `seo.list.backlink_counts`, `seo.list.backlinks`
- 竞品监控: `seo.get.domain_ranking`, `seo.list.search_competitors`, `seo.list.ranked_keywords`, `seo.list.keyword_intersections`, `seo.get.backlink_summary`, `seo.history.backlinks`, `seo.list.referring_domains`, `seo.list.backlink_anchors`, `seo.list.top_linked_pages`, `seo.list.backlink_competitors`, `seo.list.backlink_counts`, `seo.list.backlinks`
