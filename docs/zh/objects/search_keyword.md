# SearchKeyword

> 一个 Google 搜索关键词：月搜索量、单次点击费用、广告竞争度、排名难度和搜索意图，以及所查域名在这个词下的排名。

网页版：https://okdata.online/zh/docs/objects/search_keyword/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `keyword` | string | 关键词。 |
| `country` | string \| null | 搜索市场，两位国家代码（US、GB、DE 等）。 |
| `language` | string \| null | 搜索语言，两位语言代码（en、de 等）。 |
| `search_volume` | integer \| null | 近 12 个月平均每月的 Google 搜索量。 |
| `cpc` | number \| null | 搜索广告的平均单次点击费用，美元。 |
| `competition` | number \| null | 搜索广告的竞争度，0 到 1。 |
| `difficulty` | integer \| null | 进入前 10 名的难度估算，0 到 100。 |
| `intent` | string \| null | 搜索意图估算：informational（了解信息）、navigational（找某个网站）、commercial（比较选购）或 transactional（直接购买）。 |
| `monthly_searches` | object \| null | 按月的搜索量，从新到旧，键为 YYYY-MM。 |
| `rankings` | SearchRanking[] | 所查的每个域名在这个词下的排名，按传入顺序；没有查域名时为空。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### SearchRanking

| 字段 | 类型 | 说明 |
|---|---|---|
| `domain` | string \| null | 结果的域名。 |
| `url` | string \| null | 结果的链接。 |
| `title` | string \| null | 结果的标题。 |
| `type` | string \| null | 结果类型：organic（自然结果）、paid（广告）、featured_snippet（精选摘要）、local_pack（本地结果）等。 |
| `position` | integer \| null | 在同类结果里的名次，从 1 开始。 |
| `est_traffic` | number \| null | 估算每月带来的访问量。 |

## 返回 SearchKeyword 的接口

- [Google 关键词指标](https://okdata.online/zh/apis/seo/keywords/metrics/list/) (`seo.list.keyword_metrics`): $0.38/次 · 每页约 100 条结果
- [Google 相关关键词](https://okdata.online/zh/apis/seo/keywords/related/) (`seo.related.keywords`): $0.095/次 · 每页约 100 条结果
- [Google 关键词逐月搜索量](https://okdata.online/zh/apis/seo/keywords/volume/history/) (`seo.history.search_volume`): $0.38/次 · 每页约 100 条结果
- [域名有排名的关键词](https://okdata.online/zh/apis/seo/domains/keywords/list/) (`seo.list.ranked_keywords`): $0.095/次 · 每页约 100 条结果
- [两个域名的共同关键词](https://okdata.online/zh/apis/seo/keywords/intersections/list/) (`seo.list.keyword_intersections`): $0.095/次 · 每页约 100 条结果
