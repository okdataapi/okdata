# DomainRanking

> 一个域名在某个国家 Google 搜索结果里的表现：有排名的关键词数、各名次段的分布，以及估算带来的访问量和对应的广告价值。

网页版：https://okdata.online/zh/docs/objects/domain_ranking/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `domain` | string | 域名。 |
| `country` | string \| null | 搜索市场，两位国家代码（US、GB、DE 等）。 |
| `language` | string \| null | 搜索语言，两位语言代码（en、de 等）。 |
| `keywords` | integer \| null | 在 Google 自然搜索结果里有排名的关键词数。 |
| `est_traffic` | number \| null | 这些关键词估算每月带来的自然访问量。 |
| `est_traffic_cost` | number \| null | 这些访问换成搜索广告的估算花费，美元/月。 |
| `positions` | object \| null | 自然搜索结果里各名次段的关键词数："1"、"2-3"、"4-10"、"11-20"，一直到 "91-100"。 |
| `paid_keywords` | integer \| null | 投放了搜索广告的关键词数。 |
| `shared_keywords` | integer \| null | 竞争域名与所查域名都有排名的关键词数；其他情况为 null。 |
| `avg_position` | number \| null | 竞争域名在这些共同关键词上的平均名次；其他情况为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 DomainRanking 的接口

- [域名的 Google 排名概况](https://okdata.online/zh/apis/seo/domains/get/) (`seo.get.domain_ranking`): $0.045/次
- [域名的搜索竞争对手](https://okdata.online/zh/apis/seo/domains/competitors/list/) (`seo.list.search_competitors`): $0.095/次 · 每页约 100 条结果
